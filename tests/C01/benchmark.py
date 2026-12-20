"""python3 tests/C01/benchmark.py — secondi, incluso l'avvio di Python."""
import json
from pathlib import Path
from statistics import median
import subprocess
from tempfile import TemporaryDirectory
from time import perf_counter

from test_input import blocco, comando, prepara

# Su main manca il preparatore. Stesse letture e serializzazione senza controlli.
BASE = """
import json, sys
from pathlib import Path
mandato, cartella, *fonti = sys.argv[1:]
def leggi(nome):
    return (Path(cartella) / nome).read_text(encoding="utf-8")
dati = {k: leggi(k + ".txt") for k in ("brief", "vincoli", "strumenti")}
dati["mandato"] = Path(mandato).read_text(encoding="utf-8")
dati["fonti"] = {nome: leggi(nome) for nome in fonti}
print(json.dumps(dati, ensure_ascii=False))
"""


def misura(cmd, codice, atteso):
    inizio = perf_counter()
    risultato = subprocess.run(cmd, input=codice, text=True, capture_output=True, timeout=10)
    durata = perf_counter() - inizio
    risultato.check_returncode()
    if json.loads(risultato.stdout) != atteso:
        raise ValueError("Contesto diverso da quello atteso")
    return durata


def main():
    casi = {"base": BASE, "C01": blocco()}
    campioni = []
    with TemporaryDirectory() as tmp:
        cartella = Path(tmp).resolve()
        atteso = prepara(cartella, 20)
        cmd = comando(cartella, atteso["fonti"])
        for i in range(6):
            ordine = reversed(casi) if i in (2, 4) else casi
            coppia = {k: misura(cmd, casi[k], atteso) for k in ordine}
            coppia["delta"] = coppia["C01"] - coppia["base"]
            print("riscaldamento" if not i else i, coppia)
            if i:
                campioni.append(coppia)
    for k in ("base", "C01", "delta"):
        tempi = [c[k] for c in campioni]
        print(k, "mediana", median(tempi), "intervallo", min(tempi), max(tempi))
    if median(tempi) > 1:
        raise SystemExit("Superata la soglia di 1 s")
    print("Esito incerto" if max(tempi) > 1 else "OK", "— 0 errori")


if __name__ == "__main__":
    main()
