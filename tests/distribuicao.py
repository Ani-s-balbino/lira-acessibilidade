"""Exercita o servidor das quatro cópias distribuídas e as edições sem servidor."""
import hashlib
import json
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text().strip()
BASE = f"lira-acessibilidade-{VERSION}"
DIST = ROOT / "dist" / f"v{VERSION}"

class Distribuicao(unittest.TestCase):
    def test_resumos(self):
        sums = (DIST / "SHA256SUMS.txt").read_text().splitlines()
        self.assertEqual(len(sums), 7)
        for line in sums:
            digest, name = line.split("  ")
            self.assertEqual(hashlib.sha256((DIST / name).read_bytes()).hexdigest(), digest)

    def test_diretorios(self):
        for name in ["anthropic", "openai"]:
            with ZipFile(DIST / f"{BASE}-{name}.zip") as z:
                files = z.namelist()
                self.assertEqual(json.loads(z.read(".claude-plugin/plugin.json"))["version"], VERSION)
                self.assertEqual(sum(x.endswith("/SKILL.md") for x in files), 5)
                self.assertFalse(any("mcp.json" in x or x.endswith((".js", ".mjs", ".py", ".sh")) for x in files))
                self.assertEqual(sum(x.startswith("agents/") for x in files), 2 if name == "anthropic" else 0)
                if name == "openai":
                    for specialty in ["qa", "auditoria"]:
                        self.assertIn(b"Procedimento de revis", z.read(f"skills/lira-{specialty}/SKILL.md"))

    def test_servidor(self):
        with ZipFile(DIST / f"{BASE}-completa.zip") as z:
            copies = {"completa": z.read("scripts/lira-mcp.mjs")}
        with ZipFile(DIST / f"{BASE}-mcp.zip") as z:
            copies["mcp"] = z.read("lira-mcp.mjs")
            self.assertEqual(z.read(BASE+".tgz"), (DIST / (BASE+".tgz")).read_bytes())
        with tarfile.open(DIST / (BASE+".tgz")) as t:
            copies["npm"] = t.extractfile("package/lira-mcp.mjs").read()
        with ZipFile(DIST / f"{BASE}-desktop.zip") as z:
            self.assertEqual(z.read(BASE+".mcpb"), (DIST / (BASE+".mcpb")).read_bytes())
        with ZipFile(DIST / (BASE+".mcpb")) as z:
            config = json.loads(z.read("manifest.json"))
            copies["desktop"] = z.read(config["server"]["entry_point"])
        requests = [{"id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25",
                     "clientInfo":{"name":"teste","version":"1"},"capabilities":{}}},
                    {"method":"notifications/initialized"},{"id":2,"method":"tools/list"}]
        data = "".join(json.dumps({"jsonrpc":"2.0",**r})+"\n" for r in requests)
        for name, source in copies.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                self.assertEqual(source.replace(b"\r\n",b"\n"),copies["completa"])
                entry = Path(tmp) / "server.mjs"
                entry.write_bytes(source)
                proc = subprocess.run(["node", entry], input=data, capture_output=True, encoding="utf8", check=True, timeout=15)
                init, tools = [json.loads(x)["result"] for x in proc.stdout.splitlines()]
                self.assertEqual(init["serverInfo"]["version"], VERSION)
                self.assertEqual({t["name"] for t in tools["tools"]}, {"lira_revisar_qa","lira_relatorio_html"})

if __name__ == "__main__":
    unittest.main()
