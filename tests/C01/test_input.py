"""Eseguire con python3 -m unittest discover -s tests/C01 -v."""
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import unittest

REGIA = Path(__file__).resolve().parents[2] / "plugins/controcampo/skills/regia"
MANDATO = REGIA / "mandato.md"
SENTINELLA = "Il tredicesimo timbro è color amaranto."
AUDIT = """
import sys, json, os, pathlib, stat, re
# open registra anche tentativi falliti. Traccia separatamente read sui descrittori.
original = os.fdopen
def tracked(fd, **kwargs):
    file = original(fd, **kwargs)
    read = file.read
    def traced(*args):
        print('READ', os.fstat(fd).st_ino, file=sys.stderr)
        return read(*args)
    file.read = traced
    return file
os.fdopen = tracked
def audit(event, args):
    if event == 'open' and isinstance(args[0], (bytes, str)):
        print('OPEN', json.dumps(os.fsdecode(args[0])), file=sys.stderr)
sys.addaudithook(audit)
"""


def blocco():
    testo = (REGIA / "host.md").read_text(encoding="utf-8")
    codice, = re.findall(r"^```python\n(.*?)^```$", testo, re.M | re.S)
    return codice


def comando(cartella, fonti):
    return ["python3", "-I", "-S", "-", MANDATO, cartella, *fonti]


def prepara(cartella, numero=1, vincoli="Budget concordato"):
    dati = dict(brief="Presentare la bottega", vincoli=vincoli, strumenti="Browser")
    fonti = {f"fonte-{i}.txt": f"Testimonianza {i}" for i in range(1, numero + 1)}
    for nome, testo in dati.items():
        (cartella / f"{nome}.txt").write_text(testo, encoding="utf-8")
    for nome, testo in fonti.items():
        (cartella / nome).write_text(testo, encoding="utf-8")
    return dict(dati, mandato=MANDATO.read_text(encoding="utf-8"), fonti=fonti)


class Ingressi(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name).resolve()
        self.cartella = base / "cliente"
        self.cartella.mkdir()
        self.archivio = base / "archivio.txt"
        self.archivio.write_text(SENTINELLA, encoding="utf-8")

    def verifica(self, atteso, vietata=None):
        fonti = list(atteso["fonti"])
        if vietata:
            fonti.append(vietata)
        risultato = subprocess.run(comando(self.cartella, fonti), input=AUDIT + blocco(),
                                   text=True, capture_output=True, timeout=10)
        self.assertNotIn(SENTINELLA, risultato.stdout + risultato.stderr)
        letture = {self.cartella / json.loads(riga[5:])
                   for riga in risultato.stderr.splitlines() if riga.startswith("OPEN ")}
        ammessi = {MANDATO, *(self.cartella / nome for nome in atteso["fonti"]),
                   *(self.cartella / f"{k}.txt" for k in ("brief", "vincoli", "strumenti"))}
        letti = {int(riga[5:]) for riga in risultato.stderr.splitlines() if riga.startswith("READ ")}
        previsti = {p.stat().st_ino for p in ammessi - {MANDATO}}
        self.assertLessEqual(letti, previsti)
        aperture = ammessi | {self.cartella}
        if vietata in ("fonte-2.txt", "fonte-3.txt"):
            aperture.add(self.cartella / vietata)
        self.assertLessEqual(letture, aperture)
        if vietata:
            self.assertNotEqual(risultato.returncode, 0)
            self.assertEqual(risultato.stdout, "")
        else:
            self.assertEqual(risultato.returncode, 0, risultato.stderr)
            self.assertEqual(letti, previsti)
            self.assertEqual(letture - {self.cartella}, ammessi)
            self.assertEqual(json.loads(risultato.stdout), atteso)

    def test_solo_fonti_elencate(self):
        (self.cartella / "fonte-9.txt").write_text(SENTINELLA, encoding="utf-8")
        self.verifica(prepara(self.cartella, 2))

    def test_vincolo_cliente(self):
        self.verifica(prepara(self.cartella, vincoli="Mantieni il blu del marchio."))

    def test_archivio_escluso(self):
        atteso = prepara(self.cartella)
        (self.cartella / "archivio.txt").write_text(SENTINELLA, encoding="utf-8")
        (self.cartella / "fonte-2.txt").symlink_to(self.archivio)
        (self.cartella / "fonte-3.txt").hardlink_to(self.archivio)
        for nome in ("archivio.txt", "../archivio.txt", "fonte-2.txt", "fonte-3.txt"):
            with self.subTest(nome=nome):
                self.verifica(atteso, nome)


if __name__ == "__main__":
    unittest.main()
