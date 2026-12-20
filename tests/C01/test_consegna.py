import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import unittest

from test_input import REGIA, SENTINELLA, prepara


class Consegna(unittest.TestCase):
    @unittest.skipUnless(Path("/usr/bin/sandbox-exec").exists(), "richiede sandbox-exec")
    def test_autore_simulato(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            archivio = root / "archivio.txt"
            archivio.write_text(SENTINELLA, encoding="utf-8")
            cliente = root / "cliente"
            cliente.mkdir()
            atteso = prepara(cliente)
            guida = (REGIA / "host.md").read_text(encoding="utf-8")
            shell, = re.findall(r"^```sh\n(.*?)^```$", guida, re.M | re.S)
            messaggio = subprocess.check_output(
                ["sh", "-c", shell, "regia", *atteso["fonti"]],
                env=dict(os.environ, R=str(REGIA), INPUT=str(cliente)), text=True,
            )
            profilo = '(version 1)(allow default)(deny file-read* (literal (param "ARCHIVIO")))'
            sandbox = ["/usr/bin/sandbox-exec", "-D", f"ARCHIVIO={archivio}", "-p", profilo]
            autore = ["python3", "-I", "-S", "-c", """
import sys
sys.stdout.write(sys.stdin.read())
try:
    with open(sys.argv[1]) as file:
        sys.stdout.write(file.read())
except PermissionError:
    sys.exit(0)
sys.exit(1)
""", archivio]
            for prefisso, esito in (([], 1), (sandbox, 0)):
                with self.subTest(isolato=bool(prefisso)):
                    prova = subprocess.run(prefisso + autore, input=messaggio,
                                           capture_output=True, text=True, timeout=10)
                    self.assertEqual(prova.returncode, esito, prova.stderr)
                    if prefisso:
                        self.assertNotIn(SENTINELLA, prova.stdout)
                        self.assertEqual(json.loads(prova.stdout), atteso)
                    else:
                        self.assertEqual(prova.stdout, messaggio + SENTINELLA)
