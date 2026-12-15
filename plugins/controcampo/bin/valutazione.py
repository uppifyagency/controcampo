"""Regole interne Controcampo. I pesi seguono Awwwards, il verdetto è locale."""
from statistics import median
import testi

ROLES = ("art", "interaction", "utility")
WEIGHTS = {"design": 4, "usability": 3, "creativity": 2, "content": 1}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def filled(obj, *names):
    for name in names:
        check(isinstance(obj.get(name), str) and obj[name].strip(), f"Campo mancante: {name}")


def template(stage, labels=()):
    if stage == "B":
        return {"ideas": [dict(subject="", action="", composition="", mobile="", signature="", copy=testi.draft())
                          for _ in range(3)], "discard": None, "reason": "", "portfolio_review": ""}
    if stage == "A":
        return {"budget": "", "revisions": None, "task": "", "success": "",
                "references": [dict(use=use, url="", award="", date="", observation="")
                               for use in ("study", "reserved")]}
    data = {"set": ""}
    for role in ROLES:
        if stage == "impressions":
            data[role] = dict(judge="", kind="", first_impression="", reason="")
        else:
            data[role] = dict(judge="", after_use="", why="", objection="", navigation="",
                              frames="", veto=None, blocker=None,
                              scores={label: {k: dict(value=None, evidence="") for k in WEIGHTS}
                                      for label in labels})
    return data


def creative(stage, data):
    if stage == "A":
        filled(data, "budget", "task", "success")
        check(type(data["revisions"]) is int and data["revisions"] >= 0, "Limite revisioni assente")
        refs = data["references"]
        check({r["use"] for r in refs} >= {"study", "reserved"}, "Separare studio e confronto")
        for r in refs:
            filled(r, "award", "date", "url", "observation")
            check(r["url"].startswith(("https://", "http://")), "URL riferimento")
        check(len({r["url"].strip().rstrip("/") for r in refs}) == len(refs), "Riferimento ripetuto")
    else:
        filled(data, "reason", "portfolio_review")
        ideas = data["ideas"]
        check(len(ideas) == 3 and type(data["discard"]) is int and 1 <= data["discard"] <= 3,
              "Tre idee e uno scarto numerato da 1 a 3")
        for idea in ideas:
            filled(idea, "subject", "action", "composition", "mobile", "signature")
        testi.validate(ideas)
        for field in ("composition", "mobile"):
            check(len({" ".join(i[field].casefold().split()) for i in ideas}) == 3,
                  f"Direzioni ripetute: {field}")


def impressions(data, key):
    judges = set()
    for role in ROLES:
        row = data[role]
        filled(row, "judge", "reason")
        check(row["kind"] in ("human", "ai"), "Indicare human o ai")
        check(row["first_impression"] in key, "Prima scelta sconosciuta")
        judges.add(row["judge"].strip().casefold())
    check(len(judges) == 3, "Tre giudici distinti richiesti")


def evaluate(first, panel, key):
    impressions(first, key)
    check(first["set"] == panel["set"], "Set diverso")
    labels = {v: k for k, v in key.items() if v in ("candidate", "baseline", "previous")}
    totals = {tag: [] for tag in labels}
    usability = {tag: [] for tag in labels}
    changes, stops = {}, []
    votes = 0
    for role in ROLES:
        row, initial = panel[role], first[role]
        check(initial["judge"] == row["judge"], f"Giudice cambiato: {role}")
        check("first" not in row and "first_impression" not in row, "Prima scelta già congelata")
        filled(row, "why", "objection", "navigation", "frames")
        check(row["after_use"] in key, "Scelta finale sconosciuta")
        votes += row["after_use"] == labels["candidate"]
        if initial["first_impression"] != row["after_use"]:
            changes[role] = [initial["first_impression"], row["after_use"], row["why"]]
        for flag in ("veto", "blocker"):
            check(type(row[flag]) is bool, f"Indicare {flag}")
            if row[flag]:
                stops.append(f"{role} {flag}: {row['objection']}")
        check(set(row["scores"]) == set(labels.values()), "Punteggi mancanti o estranei")
        for tag, label in labels.items():
            ratings = row["scores"][label]
            total = 0
            for criterion, weight in WEIGHTS.items():
                entry = ratings[criterion]
                filled(entry, "evidence")
                value = entry["value"]
                check(type(value) is int and 1 <= value <= 10, f"Voto intero 1–10: {criterion}")
                total += value * weight
            totals[tag].append(total / 10)
            usability[tag].append(ratings["usability"]["value"])
    scores = {tag: median(values) for tag, values in totals.items()}
    ux = {tag: median(values) for tag, values in usability.items()}
    if votes < 2:
        stops.append("Meno di due preferenze finali")
    if scores["candidate"] <= scores["baseline"]:
        stops.append("Mediana non superiore al controllo")
    if ux["candidate"] < ux["baseline"]:
        stops.append("Usabilità in calo")
    return dict(promoted=not stops, reasons=stops, votes=votes, changes=changes,
                individual=totals, median=scores, usability=ux,
                human_judges=sum(first[r]["kind"] == "human" for r in ROLES))
