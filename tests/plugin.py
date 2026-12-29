import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/completa"
DIRETORIO = ROOT / "plugins/diretorios"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

class Plugin(unittest.TestCase):
    def test_marketplaces(self):
        for name in [".agents/plugins", ".claude-plugin"]:
            market = load(ROOT / name / "marketplace.json")
            self.assertEqual(market["name"], "lira-catalogo")
            source = next(p for p in market["plugins"] if p["name"] == "lira-acessibilidade")["source"]
            self.assertEqual(ROOT / (source if isinstance(source, str) else source["path"]), PLUGIN)

    def test_manifests(self):
        for name in ["", ".claude-plugin", ".codex-plugin"]:
            manifest = load(PLUGIN / name / "plugin.json")
            self.assertEqual(manifest["name"], "lira-acessibilidade")
            self.assertEqual(manifest["version"], (ROOT / "VERSION").read_text().strip())
        for name, prefix in [("mcp.json", "${PLUGIN_ROOT}/"), (".mcp.json", "${CLAUDE_PLUGIN_ROOT}/")]:
            config = load(PLUGIN / name)["mcpServers"]["lira"]
            self.assertEqual(config["command"], "node")
            self.assertEqual(config["args"], [prefix + "scripts/lira-mcp.mjs"])
            self.assertTrue((PLUGIN / "scripts/lira-mcp.mjs").is_file())

    def test_namespace_mcp(self):
        server = load(ROOT / "mcp/server.json")
        npm = load(ROOT / "mcp/package.json")
        owner = server["repository"]["url"].split("/")[3]
        self.assertEqual(owner, "Ani-s-balbino")
        self.assertEqual(server["name"], f"io.github.{owner}/{npm['name']}")
        self.assertEqual(npm["mcpName"], server["name"])

    def test_profiles(self):
        skills = list((PLUGIN / "skills").glob("*/SKILL.md"))
        agents = list((PLUGIN / "agents").glob("*.md"))
        self.assertEqual((len(skills), len(agents)), (5, 2))
        main = (PLUGIN / "skills/lira/SKILL.md").read_text(encoding="utf-8")
        for file in skills + agents:
            name = file.parent.name if file in skills else file.stem
            self.assertIn("name: " + name + "\n", file.read_text(encoding="utf-8"))
            self.assertIn(name, main)
            if file in agents:
                self.assertIn("tools: Read, Grep, Glob", file.read_text(encoding="utf-8"))

    def test_pacote_do_diretorio(self):
        manifest = load(DIRETORIO / ".claude-plugin/plugin.json")
        self.assertEqual(manifest["name"], "lira-acessibilidade")
        self.assertEqual(manifest["version"], (ROOT / "VERSION").read_text().strip())
        for nome in [".mcp.json", "mcp.json", "plugin.json", ".codex-plugin", "scripts"]:
            self.assertFalse((DIRETORIO / nome).exists(), nome)
        self.assertNotIn("mcpServers", manifest)
        for pasta in ["skills", "agents", "assets"]:
            origem = {p.relative_to(PLUGIN): p.read_bytes() for p in (PLUGIN / pasta).rglob("*") if p.is_file()}
            copia = {p.relative_to(DIRETORIO): p.read_bytes() for p in (DIRETORIO / pasta).rglob("*") if p.is_file()}
            self.assertEqual(copia.keys(), origem.keys(), pasta)
            for nome in origem:
                self.assertEqual(copia[nome].replace(b"\r\n", b"\n"), origem[nome].replace(b"\r\n", b"\n"), nome)

if __name__ == "__main__":
    unittest.main()
