"""Sincroniza apenas os recursos de execução da skill. --check não escreve."""
import argparse
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
source = root / "lira"
dest = root / "plugins/completa/skills/lira"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
paths = [source / "SKILL.md", source / "LICENSE"]
for folder in ("modules", "references"):
    paths.extend((source / folder).rglob("*.md"))
expected = {path.relative_to(source) for path in paths}
for file in paths:
    target = dest / file.relative_to(source)
    # Preserva quebras explícitas de Markdown sem espaços no fim da linha.
    text = file.read_text(encoding="utf-8").rstrip() + "\n"
    if file.suffix == ".md":
        text = re.sub(r" {2,}\n", lambda _: chr(92) + "\n", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    if not args.check:
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_text(text, encoding="utf-8")
    if not target.exists() or target.read_text(encoding="utf-8") != text:
        raise SystemExit(f"Atualize o pacote. Diferença em {target.name}")
extra = {p.relative_to(dest) for p in dest.rglob("*") if p.is_file()} - expected
if extra:
    raise SystemExit(f"Confira arquivos extras no pacote {extra}")
print(f"{len(paths)} arquivos conferidos.")

# Pacote para o diretório da Anthropic: mesmos textos, sem servidor MCP nem scripts.
plugin = root / "plugins/completa"
directory = root / "plugins/diretorios"
copies = [plugin / "LICENSE"]
for folder in ("skills", "agents", "assets"):
    copies.extend(path for path in (plugin / folder).rglob("*") if path.is_file())
for file in copies:
    target = directory / file.relative_to(plugin)
    content = file.read_bytes().replace(b"\r\n", b"\n")
    if not args.check:
        target.parent.mkdir(exist_ok=True, parents=True)
        target.write_bytes(content)
    if not target.exists() or target.read_bytes().replace(b"\r\n", b"\n") != content:
        raise SystemExit(f"Atualize o pacote do diretório. Diferença em {target.name}")
own = {Path("README.md"), Path("INFORMACOES.md"), Path(".claude-plugin/plugin.json")}
expected = {path.relative_to(plugin) for path in copies} | own
extra = {p.relative_to(directory) for p in directory.rglob("*") if p.is_file()} - expected
if extra:
    raise SystemExit(f"Confira arquivos extras no pacote do diretório {extra}")
print(f"{len(copies)} arquivos conferidos no pacote do diretório.")
# Recursos de execução compartilhados pelas distribuições locais.
for folder in ["desktop", "mcp"]:
    for original in [plugin / "scripts/lira-mcp.mjs", plugin / "LICENSE"]:
        target = root / folder / original.name
        data = original.read_bytes().replace(b"\r\n", b"\n")
        if not args.check:
            target.write_bytes(data)
        if not target.exists() or target.read_bytes().replace(b"\r\n", b"\n") != data:
            raise SystemExit(f"Sincronize {folder}/{target.name}")
