#!/usr/bin/env python3
"""Controcampo. A local ledger for creative work, not a visual scoring model."""
from __future__ import annotations
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import signal
import subprocess
import sys
import zipfile
import valutazione as review
import sequenza
import studio
import design_lint
import testi

HOME = Path(__file__).resolve().parents[1]
VERSION = json.loads((HOME / ".codex-plugin/plugin.json").read_text())["version"]
STAGES = dict(zip("ABCDEFGH", (
    "strategia e fonti", "idee", "produzione", "confronto cieco",
    "prototipo", "sito e contratto", "prove tecniche", "giuria finale")))
IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
CLIPS = {".webm", ".mp4", ".mov"}
ALLOWED = IMAGES | CLIPS | {".css", ".js", ".html", ".avif", ".woff2", ".svg", ".mjs", ".mp3", ".ogg", ".glb", ".wasm", ".vtt"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def stamp():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def dump(path, data):
    tmp = path.with_name("." + secrets.token_hex(8))
    tmp.write_text(encode(data) + "\n")
    tmp.replace(path)


def read(path):
    return json.loads(path.read_text())


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def digest(data):
    return hashlib.sha256(encode(data).encode()).hexdigest()


def folder(path):
    require(not path.is_symlink() and path.is_dir(), f"Directory richiesta, niente link: {path}")
    return path


def file(path):
    require(not path.is_symlink() and path.is_file() and path.stat().st_size, f"File vuoto, link o mancante: {path}")
    return path


def fingerprint(root):
    if root.is_file():
        return {root.name: sha(file(root))}
    result = {}
    for p in sorted(folder(root).rglob("*")):
        require(not p.is_symlink() and (p.is_file() or p.is_dir()), f"Materiale non regolare: {p}")
        if p.is_file():
            result[p.relative_to(root).as_posix()] = sha(p)
    return result


def event(kind, **fields):
    entry = dict(time=stamp(), event=kind, version=VERSION, **fields)
    with (log / "events.jsonl").open("a") as out:
        out.write(encode(entry) + "\n")
        out.flush()
        os.fsync(out.fileno())
    return entry


def text_fields(obj, *fields):
    require(isinstance(obj, dict), "Oggetto JSON richiesto")
    for k in fields:
        require(isinstance(obj.get(k), str) and obj[k].strip(), f"Campo testuale assente: {k}")


def pick(path, stem, extensions=IMAGES):
    candidates = [p for p in folder(path).iterdir() if p.stem == stem and p.suffix.lower() in extensions]
    require(len(candidates) == 1, f"Atteso un solo {path}/{stem} fra {sorted(extensions)}")
    return file(candidates[0])


def probe(path, video=False):
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
           "stream=width,height:format=duration", "-of", "json", str(path.resolve())]
    p = subprocess.run(cmd, capture_output=True, timeout=20)
    streams = json.loads(p.stdout or b'{}')
    require(p.returncode == 0 and streams.get("streams"), f"Media non leggibile: {path}")
    s = streams["streams"][0]
    require(s.get("width") and s.get("height"), f"Dimensioni mancanti: {path}")
    if video:
        sec = float(streams["format"].get("duration", 0))
        require(10 <= sec <= 20, f"Clip di {sec}s fuori da 10–20s")
    return s["width"], s["height"]


def start(source, goal):
    require(source.strip() and goal.strip(), "Indica brand e obiettivo")
    path = Path(source).expanduser()
    if source.startswith(("https://", "http://")):
        kind = "url"
    elif path.exists():
        require(not path.is_symlink(), "Sorgente simbolica")
        path = path.resolve()
        require(not work.is_relative_to(path) and not path.is_relative_to(work), "Separa gli originali dal progetto")
        source, kind = str(path), "local"
        fingerprint(path)
    else:
        require(not source.startswith(("/", "./", "../", "~")), "Sorgente locale assente")
        kind = "name"
    item = dict(version=VERSION, kind=kind, source=source, goal=goal)
    src = log / "intake.json"
    if src.exists():
        require(item == read(src), "Brief diverso. Scegli una nuova cartella")
    else:
        dump(src, item)
        event("start", intake=digest(item))
    for stage in STAGES:
        target = work / stage
        target.mkdir(exist_ok=True)
        folder(target)
    return status()


def inputs():
    item = read(file(log / "intake.json"))
    require(item.get("version") == VERSION, "Registro storico. Usa la versione originale e crea un nuovo progetto")
    if item["kind"] == "local":
        item["materials"] = fingerprint(Path(item["source"]))
    return digest(item)


def state():
    parent = inputs()
    seals = {}
    with file(log / "events.jsonl").open() as stream:
        for line in stream:
            row = json.loads(line)
            if row["event"] == "seal":
                seals[row["receipt"]["stage"]] = row["receipt"]
    for stage in STAGES:
        path = log / f"{stage}.json"
        if not path.exists():
            return stage, "da produrre", parent
        s = read(file(path))
        if s != seals.get(stage):
            return stage, "ricevuta diversa dal registro", parent
        if s["parent"] != parent or s["files"] != fingerprint(work / stage):
            return stage, "fonti o prove cambiate", parent
        if stage == "H" and s["initial"] != digest(frozen(s["set"], parent)):
            return stage, "Prima impressione cambiata", parent
        if stage in ("D", "H"):
            try:
                attached = verify_set(s["set"], parent)
            except (ValueError, KeyError, OSError):
                attached = None
            if attached != s["blind"]:
                return stage, "confronto cambiato", parent
        parent = digest(s)
    return None, "verifiche registrate. Nessun permesso di pubblicazione", parent


def status():
    stage, why, parent = state()
    return dict(next=stage, role=STAGES.get(stage), reason=why, last_valid=parent,
                invalid=list(STAGES)[ord(stage) - 65:] if stage else [], version=VERSION)


def seal(stage):
    current, reason, _ = state()
    require(current is None or stage <= current, f"Prima riprendi da {current}: {reason}")
    root = folder(work / stage)
    files = fingerprint(root)
    path = log / f"{stage}.json"
    deps = parent_for(stage)
    if current is None or stage < current:
        return dict(unchanged=stage, receipt=digest(read(path)), **status())
    extra = validate(stage, root, deps) or {}
    if path.exists():
        old = read(path)
        require(old["parent"] == deps or old["files"] != files,
                f"Prove {stage} immutate dopo la revisione a monte. Ripeti il lavoro e documentalo")
    require(files == fingerprint(root) and deps == parent_for(stage) and state()[0] == stage,
            "File cambiati durante la verifica")
    item = dict(stage=stage, files=files, parent=deps, sealed=stamp(), version=VERSION, **extra)
    event("seal", receipt=item)
    dump(path, item)
    return dict(sealed=stage, receipt=digest(item), **status())


def parent_for(stage):
    return inputs() if stage == "A" else digest(read(log / f"{chr(ord(stage)-1)}.json"))


def chosen_copy():
    return testi.selected(read(file(work / "B/studio.json")), read(file(log / "D.json"))["choice"])


def validate(stage, root, parent):
    doc = dict(A="brief", B="idee", C="asset", E="regia", F="contratto").get(stage)
    if doc:
        require(file(root / (doc + ".md")).read_text().strip(), f"Scrivi {doc}.md")
    if stage in ("A", "B"):
        review.creative(stage, read(file(root / "studio.json")))
    if stage == "C":
        pairs = []
        for n in ("1", "2"):
            shots = {k: pick(root / n, k) for k in "key desktop mobile interno inizio mezzo fine".split()}
            for shot in shots.values():
                probe(shot)
            pairs.append((sha(shots["desktop"]), sha(shots["mobile"])))
            require(len({sha(shots[k]) for k in ("inizio", "mezzo", "fine")}) == 3, "Tre momenti distinti richiesti")
        require(all(a != b for a, b in zip(*pairs)), "Servono due concept diversi")
        studio.inspect(folder(root / "studio"))
    if stage == "D":
        return first_review(root, parent)
    if stage == "E":
        probe(pick(root, "clip", CLIPS), True)
        motion = read(file(root / "movimento.json"))
        text_fields(motion, "mode", "reason")
        require(motion["mode"] in ("sequence", "native"), "Tipo movimento sconosciuto")
        if motion["mode"] == "sequence":
            book = sequenza.load(folder(root / "sequenza"))
            require(book["plan"].get("prompt_agent"), "Manca agente Uppify per la sequenza")
            sequenza.inspect(root / "sequenza")
        else:
            require(not (root / "sequenza").exists(), "Sequenza presente con modo nativo")
    if stage == "F":
        file(folder(root / "site") / "index.html")
        approved_files()
        frames = root.parent / "E/sequenza"
        hashes = [r["image"] for r in sequenza.inspect(frames)] if frames.exists() else []
        studio.inspect(root.parent / "C/studio", root / "site", hashes)
    if stage == "G":
        qa(root)
        testi.verify(chosen_copy(), read(file(root / "copy.json")), root)
        design_lint.reviewed(work / "F/site", folder(root / "design"))
    if stage == "H":
        return jury(root, parent)


def set_path(name):
    require(isinstance(name, str) and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,80}", name), "Nome confronto non valido")
    return log / "blind" / name


def verify_set(name, parent):
    folder(log / "blind")
    dest = folder(set_path(name))
    item = read(file(dest / "key.json"))
    require(item["parent"] == parent, "Confronto per una revisione superata")
    require(item["files"] == fingerprint(dest / "public"), "Materiali del confronto modificati")
    for path, expected in item["files"].items():
        label, name_ = Path(path).parts
        original_dir = folder(Path(item["sources"][item["key"][label]]))
        original = pick(original_dir, Path(name_).stem, CLIPS if Path(name_).stem == "clip" else IMAGES)
        require(original.name == name_, "Formato originale cambiato")
        require(sha(file(original)) == expected, f"Originale del confronto cambiato: {original}")
    with (log / "events.jsonl").open() as stream:
        receipts = (json.loads(row) for row in stream)
        require(any(r.get("event") == "blind" and r["name"] == name and r["digest"] == digest(item)
                    for r in receipts), "Chiave alterata o non registrata")
    return digest(item)


def blind(name, refs, final, previous=None):
    stage, _, parent = state()
    require(stage == ("H" if final else "D"), f"Confronto non disponibile. Prossima fase {stage}")
    dest = set_path(name)
    (log / "blind").mkdir(exist_ok=True)
    folder(log / "blind")
    require(not dest.exists(), "Confronto già esistente. Cambia nome")
    require(len(refs) >= 2, "Servono almeno due riferimenti, oppure baseline e riferimento per la giuria finale")
    sources = {"candidate": work / "G" / "screens"} if final else {k: work / "C" / k for k in ("1", "2")}
    for i, ref in enumerate(refs):
        tag = "baseline" if final and i == 0 else f"ref{i+1}"
        sources[tag] = folder(Path(ref)).resolve()
    if previous:
        require(final, "La versione precedente è ammessa solo nella giuria finale")
        sources["previous"] = folder(Path(previous)).resolve()
    order = list(sources)
    secrets.SystemRandom().shuffle(order)
    key, media, sizes = {}, {}, {}
    for i, tag in enumerate(order):
        label = f"P{i+1:02}"
        key[label] = tag
        shots = {k: pick(sources[tag], k) for k in ("desktop", "mobile")}
        if final:
            shots["clip"] = pick(sources[tag], "clip", CLIPS)
        for k, p in shots.items():
            size = probe(p, k == "clip")
            require(sizes.setdefault(k, size) == size, f"{p} ha dimensioni {size}, attese {sizes[k]}")
            media[f"{label}/{k}{p.suffix.lower()}"] = p
    for k in sizes:
        seen = {}
        for path, target in media.items():
            if Path(path).stem != k:
                continue
            tag = key[Path(path).parts[0]]
            others = seen.setdefault(sha(target), set())
            # A motion-only experiment intentionally keeps both stills unchanged.
            if others:
                require(previous and k != "clip" and others | {tag} == {"previous", "candidate"},
                        f"{k} duplicato nel confronto")
            others.add(tag)
    original_hashes = {k: sha(p) for k, p in media.items()}
    public = dest / "public"
    public.mkdir(parents=True)
    for path, src in media.items():
        (public / path).parent.mkdir(exist_ok=True)
        shutil.copyfile(src, public / path)
    require(state()[2] == parent and fingerprint(public) == original_hashes and
            all(sha(p) == original_hashes[k] for k, p in media.items()),
            "Checkpoint cambiato durante la preparazione del confronto")
    item = dict(key=key, parent=parent, files=fingerprint(public), sources={k: str(v) for k,v in sources.items()})
    dump(dest / "key.json", item)
    event("blind", name=name, digest=digest(item), final=final)
    return dict(set=name, public=str(public), sizes=sizes)


def check_veto(stage, parent):
    with (log / "events.jsonl").open() as stream:
        for line in stream:
            row = json.loads(line)
            require(not (row.get("event") == "veto" and row.get("stage") == stage and
                         row.get("parent") == parent), "Veto già registrato. Riprendi dalla fase responsabile")


def first_review(root, parent):
    check_veto("D", parent)
    obj = read(file(root / "giudizio.json"))
    text_fields(obj, "judge", "choice", "why", "objection")
    name = obj.get("set")
    if not name:
        current = [p.parent.name for p in (log / "blind").glob("*/key.json") if read(p)["parent"] == parent]
        require(len(current) == 1, "Indica set in giudizio.json")
        name = current[0]
    h = verify_set(name, parent)
    key = read(set_path(name) / "key.json")["key"]
    require(obj["choice"] in ("1", "2", "none"), "Decodifica choice in 1, 2 o none")
    if obj["choice"] == "none":
        event("veto", stage="D", parent=parent, decision=obj)
        raise ValueError("Veto creativo. Torna a B o C e conserva il tentativo")
    require(key.get(obj.get("label")) == obj["choice"], "Abbinamento errato")
    return {"set": name, "blind": h, "choice": obj["choice"]}


QA = "desktop tablet mobile intermediate landscape keyboard touch reduced zoom slow fallback change interrupt back invalid outcome persistence a11y performance layout weight".split()


def qa(root):
    results = read(file(root / "qa.json"))
    for test in QA:
        item = results.get(test, {})
        require(item.get("pass") is True, f"Verifica mancante o fallita: {test}")
        text_fields(item, "evidence", "observation")
        evidence = root / item["evidence"]
        require(evidence.resolve().is_relative_to(root) and evidence.resolve() != (root / "qa.json"),
                "Prova esterna o circolare")
        file(evidence)
    for name in ("desktop", "mobile"):
        probe(pick(root / "screens", name))
    probe(pick(root / "screens", "clip", CLIPS), True)


def frozen(name, parent):
    with file(log / "events.jsonl").open() as stream:
        records = [r["decision"] for r in map(json.loads, stream)
                   if r["event"] == "impressions" and r["parent"] == parent]
    require(len(records) == 1 and records[0]["set"] == name,
            "Prima impressione non registrata per questo confronto")
    return records[0]


def freeze():
    stage, _, parent = state()
    require(stage == "H", "Completa G prima della giuria")
    check_veto(stage, parent)
    data = read(file(work / "H/impressioni.json"))
    name = data["set"]
    verify_set(name, parent)
    key = read(set_path(name) / "key.json")["key"]
    review.impressions(data, key)
    with file(log / "events.jsonl").open() as stream:
        require(not any(r["event"] == "impressions" and r["parent"] == parent
                        for r in map(json.loads, stream)), "Prima impressione già registrata")
    event("impressions", parent=parent, decision=data)
    return dict(set=name, initial=digest(data))


def jury(root, parent):
    check_veto("H", parent)
    data = read(file(root / "giuria.json"))
    text_fields(data, "set")
    h = verify_set(data["set"], parent)
    key = read(set_path(data["set"]) / "key.json")["key"]
    first = frozen(data["set"], parent)
    require(first == read(file(root / "impressioni.json")), "Prima impressione modificata")
    report = review.evaluate(first, data, key)
    if not report["promoted"]:
        event("veto", stage="H", parent=parent, decision=data, report=report)
        raise ValueError("Giuria non promuove. " + " / ".join(report["reasons"]))
    return dict(set=data["set"], blind=h, initial=digest(first), report=report)


def run_attempt(label, timeout, cmd):
    require(0 < timeout <= 3600 and cmd, "Timeout maggiore di 0 e fino a 3600 secondi e comando richiesti")
    before = status()
    require(before["next"], "Lavoro concluso")
    for attempt in (1, 2):
        require(status() == before, "Checkpoint cambiato. Riprendi da status")
        nonce = secrets.token_hex(8)
        event("attempt", id=nonce, label=label, attempt=attempt, parent=before["last_valid"])
        with (log / (nonce + ".txt")).open("wb") as stream:
            try:
                p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
            except OSError as err:
                event("failed", id=nonce, error=str(err))
                raise
            try:
                code = p.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(p.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                p.wait()
                event("timeout", id=nonce, seconds=timeout)
                continue
        event("exit", id=nonce, code=code)
        require(code == 0, f"Comando fallito ({code}). Leggi {nonce}.txt")
        require(status() == before, "Checkpoint cambiato durante la prova")
        return {"log": str(log / (nonce + ".txt")), "attempt": attempt}
    raise ValueError("Due timeout. Cambia metodo e riprendi dal checkpoint")


def approved_files():
    site = work / "F/site"
    approved = read(file(work / "F/release.json"))
    require(isinstance(approved, dict) and approved == fingerprint(site), "Verifica diritti e hash di tutti i file del sito")
    for key in approved:
        p = Path(key)
        require(p.suffix.lower() in ALLOWED and not any(q.startswith(".") for q in p.parts),
                f"Formato o file riservato: {key}")
        require(not re.search(r"(^|[/_.-])(prompt|private|research|references|secrets?|draft|credentials)([/_.-]|$)", key, re.I),
                f"File riservato: {key}")
    return approved


def deliver(target):
    require(not status()["next"], "Prove incomplete")
    dest = Path(target).resolve()
    require(not dest.is_relative_to(work) and dest.suffix == ".zip", "Scegli un nuovo ZIP esterno")
    site = work / "F/site"
    approved = approved_files()
    created = False
    try:
        with zipfile.ZipFile(dest, "x", compression=zipfile.ZIP_DEFLATED) as z:
            created = True
            for key, expected in approved.items():
                data = file(site / key).read_bytes()
                require(hashlib.sha256(data).hexdigest() == expected, f"Modifica durante la consegna: {key}")
                z.writestr(key, data)
        require(not status()["next"], "Checkpoint cambiato durante la consegna")
        return event("delivered", package=str(dest), hash=sha(dest), files=len(approved))
    except BaseException:
        if created:
            dest.unlink()
        raise


def form(stage):
    if stage == "copy":
        require(state()[0] in ("E", "F", "G", "H", None), "Prima completa D")
        return chosen_copy()
    if stage == "copy-check":
        return testi.checks()
    if stage == "D":
        return dict.fromkeys("judge set label choice why objection".split(), "")
    if stage == "G":
        return {k: {"pass": False, "evidence": "", "observation": ""} for k in QA}
    if stage in ("A", "B", "impressions"):
        return review.template(stage)
    if stage == "H":
        name = read(file(work / "H/impressioni.json"))["set"]
        parent = parent_for("H")
        verify_set(name, parent)
        first = frozen(name, parent)
        key = read(set_path(name) / "key.json")["key"]
        form_data = review.template(stage, [k for k, v in key.items() if v in ("candidate", "baseline", "previous")])
        form_data["set"] = name
        for role in review.ROLES:
            form_data[role]["judge"] = first[role]["judge"]
        return form_data
    if stage == "cycle":
        return dict.fromkeys("hypothesis variant constants before after judgment objection method cost decision".split(), "")
    raise ValueError("Scegli A, B, D, G, copy, copy-check, impressions, H o cycle")


def cli():
    global work, log
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=VERSION)
    sub = parser.add_subparsers(dest="action", required=True)
    for name, args in dict(start="source goal", status="", seal="stage", blind="name",
                           attempt="label seconds", deliver="target", inventory="", freeze="", report="", cycle="record", form="stage").items():
        s = sub.add_parser(name)
        s.add_argument("work")
        for arg in args.split():
            s.add_argument(arg)
        if name == "blind":
            s.add_argument("refs", nargs="+")
            s.add_argument("--final", action="store_true")
            s.add_argument("--previous", metavar="SCREENS")
        if name == "attempt":
            s.add_argument("cmd", nargs=argparse.REMAINDER)
    a = parser.parse_args()
    work = Path(a.work).resolve()
    log = work / ".regia"
    os.umask(0o077)
    if a.action == "start":
        log.mkdir(parents=True, exist_ok=True)
    with (folder(log) / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if a.action == "start":
            return start(a.source, a.goal)
        inputs()
        if a.action == "freeze":
            return freeze()
        if a.action == "report":
            current = status()
            with file(log / "events.jsonl").open() as stream:
                history = [r.get("receipt", r) for r in map(json.loads, stream)]
            return dict(status=current, history=[r for r in history if "report" in r])
        if a.action == "status":
            return status()
        if a.action == "form":
            return form(a.stage)
        if a.action == "seal":
            require(a.stage in STAGES, "Fase A–H richiesta")
            return seal(a.stage)
        if a.action == "blind":
            return blind(a.name, a.refs, a.final, a.previous)
        if a.action == "attempt":
            return run_attempt(a.label, float(a.seconds), a.cmd)
        if a.action == "inventory":
            return fingerprint(work / "F/site")
        if a.action == "cycle":
            obj = read(file(Path(a.record)))
            text_fields(obj, "hypothesis", "variant", "constants", "before", "after", "judgment",
                        "objection", "method", "cost", "decision")
            return event("cycle", checkpoint=status()["last_valid"], record=obj)
        return deliver(a.target)


if __name__ == "__main__":
    try:
        print(encode(cli()))
    except (ValueError, KeyError, TypeError, AttributeError, OSError, subprocess.SubprocessError) as e:
        print(encode({"error": str(e)}), file=sys.stderr)
        sys.exit(2)
