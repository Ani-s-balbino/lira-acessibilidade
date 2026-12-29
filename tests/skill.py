"""Verificações locais sem dependências. Execute com python tests/skill.py."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "lira"

def read(path):
    return path.read_text(encoding="utf-8-sig")

class Pacote(unittest.TestCase):
    def test_modulos(self):
        main = read(SKILL / "SKILL.md")
        modules = set(re.findall(r"\((modules/[^)]+\.md)\)", main))
        self.assertEqual(len(modules), 12)
        self.assertEqual(modules, {p.relative_to(SKILL).as_posix() for p in (SKILL / "modules").glob("*.md")})
        self.assertIn("### 16.7", main)
        self.assertIn("serie-2.0-mapa-de-referencias.md", main)
        self.assertIn("surdocegueira", main)
        self.assertIn("autorização explícita", main)

    def test_links(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for url in re.findall(r"\]\(([^)]+)\)", read(path)):
                target = unquote(url.split("#")[0])
                if target and ":" not in target:
                    self.assertTrue((path.parent / target).exists(), (path, target))

    def test_cenarios(self):
        cases = list((SKILL / "evals").glob("*/case.yaml"))
        self.assertEqual(len(cases), 22)
        total = 0
        for case in cases:
            base = case.parent
            with self.subTest(cenario=base.name):
                self.assertIn("name: " + base.name, read(case))
                self.assertIn("expected_outcome:", read(case))
                self.assertTrue(read(base / "prompt.md").strip())
                checks = list((base / "graders").glob("*.md"))
                self.assertGreater(len(checks), 0)
                for check in checks:
                    self.assertTrue(read(check).strip())
                total += len(checks)
        self.assertEqual(total, 112)

    def test_versao(self):
        version = re.search(r'(?m)^version: "([^"]+)"', read(ROOT / "CITATION.cff"))[1]
        for path in [ROOT / "README.md", SKILL / "README.md", SKILL / "SKILL.md",
                     SKILL / "references/README.md", SKILL / "reports/changelog.md"]:
            self.assertIn(version, read(path), path)

if __name__ == "__main__":
    unittest.main()
