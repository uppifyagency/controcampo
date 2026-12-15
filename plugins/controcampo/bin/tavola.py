"""Private, offline composition board from pairs of desktop and mobile captures."""
import argparse
from base64 import b64encode
from html import escape
from pathlib import Path
import subprocess
from regia import pick


def thumbnail(path):
    result = subprocess.run(["ffmpeg","-v","error","-i",str(path.resolve()),"-frames:v","1",
                             "-vf","scale=640:640:force_original_aspect_ratio=decrease",
                             "-c:v","mjpeg","-q:v","3","-f","image2pipe","-"],
                            capture_output=True, check=True, timeout=25)
    if not result.stdout:
        raise ValueError(f"Nessun fotogramma in {path}")
    return b64encode(result.stdout).decode("ascii")


def board(groups):
    yield """<!doctype html><html lang="it"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Controcampo · Confronto delle aperture</title>
<style>
body{background:#eeeae2;color:#272823;margin:4vw;font:16px system-ui}
h1{font:clamp(34px,5vw,68px)/1 Georgia;margin:0 0 16px}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));gap:2em;margin-top:24px}
figure{margin:0;border-top:1px solid;padding-top:12px}
figcaption{margin-bottom:14px;font-weight:600}img{width:100%;display:block}
section{display:grid;grid-template-columns:3.35fr 1fr;gap:6px;align-items:start;overflow:hidden}
label{display:inline-block;padding:10px 12px 10px 0}
#mono:checked~main img{filter:grayscale(1)}
#blur:checked~main section{filter:blur(5px) grayscale(1)}
#mobile:checked~main section{display:block}
#mobile:checked~main img:first-child{display:none}
#mobile:checked~main img:last-child{max-width:320px;margin:auto}
#mobile:checked~main{grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr))}
</style><h1>Confronto delle aperture</h1>
<p>Osserva prima i pieni e i vuoti. Poi controlla se il gesto e la gerarchia cambiano sul telefono.</p>
<input id="mono" type="checkbox"><label for="mono">Monocromia</label>
<input id="blur" type="checkbox"><label for="blur">Solo masse</label>
<input id="mobile" type="checkbox"><label for="mobile">Solo telefono</label><main>"""
    for i, group in enumerate(groups, 1):
        label, folder = group.split("=", 1)
        yield f"<figure><figcaption>{i:02} · {escape(label)}</figcaption><section>"
        for size in ("desktop","mobile"):
            data = thumbnail(pick(Path(folder),size))
            yield f'<img alt="{escape(label)} {size}" src="data:image/jpeg;base64,{data}">'
        yield "</section></figure>"
    yield "</main></html>"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("groups", nargs="+", metavar="NOME=CARTELLA")
    args = parser.parse_args()
    html = "\n".join(board(args.groups))
    with args.output.open("x", encoding="utf-8") as f:
        f.write(html)
