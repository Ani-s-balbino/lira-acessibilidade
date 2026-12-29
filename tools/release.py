"""Atualiza versões e monta as distribuições sem publicar em registros externos."""
import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "lira-acessibilidade"
FULL = ROOT / "plugins/completa"
DIRECTORY = ROOT / "plugins/diretorios"
VERSION = ROOT / "VERSION"
MANIFESTS = [*sorted((ROOT / "plugins").rglob("plugin.json")), ROOT / "desktop/manifest.json",
             ROOT / "mcp/package.json", ROOT / "mcp/server.json"]
TEXTS = ["README.md", "CITATION.cff", "lira/SKILL.md", "lira/README.md",
         "lira/references/README.md", "plugins/diretorios/README.md",
         "plugins/completa/README.md", "plugins/completa/scripts/lira-mcp.mjs"]

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def read(path):
    return path.read_text(encoding="utf-8")

def encode(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"

def run(*args, cwd=ROOT):
    subprocess.run(args, cwd=cwd, check=True)

def version_tuple(value):
    require(re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", value),
            "Use a versão numérica MAJOR.MINOR.PATCH.")
    return tuple(map(int, value.split(".")))

def change(old, new, note):
    require(version_tuple(new) > version_tuple(old), "A nova versão precisa ser maior.")
    require(note and note.strip() and "\n" not in note, "Descreva a mudança em --nota.")
    today = date.today()
    changes = {VERSION: new + "\n"}
    for path in MANIFESTS:
        obj = json.loads(read(path))
        require(obj["version"] == old, f"Versão divergente em {path}")
        obj["version"] = new
        for package in obj.get("packages", []):
            package["version"] = new
        changes[path] = encode(obj)
    for relative in TEXTS:
        path = ROOT / relative
        text = read(path)
        require(old in text, f"Versão ausente em {relative}")
        text = text.replace(old, new, 1)
        if relative == "CITATION.cff":
            text = re.sub('(?m)^date-released: .*', f'date-released: "{today.isoformat()}"', text)
        if relative == "lira/README.md":
            text = re.sub(r'Versão [0-9.]+ \([0-9/]+\)', f'Versão {new} ({today:%d/%m/%Y})', text, count=1)
        changes[path] = text
    log = ROOT / "lira/reports/changelog.md"
    heading, body = read(log).split("\n", 1)
    changes[log] = f"{heading}\n\n## {new} ({today:%d/%m/%Y})\n\n- {note.strip()}\n{body}"
    for path, text in changes.items():
        path.write_text(text, encoding="utf-8", newline="\n")
    run(sys.executable, "tools/sync.py")

def check(version):
    version_tuple(version)
    for path in MANIFESTS:
        obj = json.loads(read(path))
        expected = "io.github.Ani-s-balbino/" + NAME if path.name == "server.json" else NAME
        require((obj["name"], obj["version"]) == (expected, version), f"Confira {path}")
    npm = json.loads(read(ROOT / "mcp/package.json"))
    registry = json.loads(read(ROOT / "mcp/server.json"))
    entry = registry["packages"][0]
    require((entry["identifier"], entry["version"], registry["name"]) ==
            (npm["name"], version, npm["mcpName"]), "Metadados do registro divergentes")
    for relative in TEXTS:
        require(version in read(ROOT / relative), f"Confira {relative}")
    run(sys.executable, "tools/sync.py", "--check")
    run(sys.executable, "tests/skill.py")
    run(sys.executable, "tests/plugin.py")
    run("node", "--test", "tests/mcp.test.mjs")

def tree(source):
    files = {}
    for path in sorted(source.rglob("*")):
        require(not path.is_symlink(), f"Link simbólico inesperado em {path}")
        if path.is_file():
            key = path.relative_to(source).as_posix()
            require(path.name == "LICENSE" or path.suffix in {".json",".md",".svg",".png",".mjs"},
                    f"Arquivo não previsto em {key}")
            data = path.read_bytes()
            files[key] = data if path.suffix == ".png" else data.replace(b"\r\n", b"\n")
    return files

def archive(path, files):
    with zipfile.ZipFile(path, "w") as output:
        for name, data in sorted(files.items()):
            item = zipfile.ZipInfo(name)
            item.external_attr = (0o100755 if name.endswith(".mjs") else 0o100644) << 16
            output.writestr(item, data, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path) as result:
        require(result.testzip() is None and set(result.namelist()) == set(files), "Erro no ZIP")

def skills_only(source):
    files = {key: data for key, data in source.items() if not key.startswith("agents/")}
    for agent, skill in [("inspecao","auditoria"),("reteste","qa")]:
        body = source[f"agents/lira-{agent}.md"].decode().split("---",2)[2].strip()
        key = f"skills/lira-{skill}/SKILL.md"
        files[key] += f"\n## Procedimento de revisão\n\n{body}\n".encode()
    main = "skills/lira/SKILL.md"
    text = files[main].decode().replace("No Codex e no Claude Code, confira", "Confira")
    text = re.sub(r"Os perfis de subagente .*?\n",
                  "Use as rotinas de inspeção e reteste das skills de auditoria e QA. Informe se a revisão foi sequencial.\n", text)
    files[main] = text.encode()
    files["README.md"] = files["README.md"].replace(
        "Dois perfis de subagente, somente de leitura: inspeção e reteste.".encode(),
        "Rotinas de inspeção e reteste incluídas nas skills de auditoria e QA.".encode())
    return files

def pack(version):
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    stem = f"{NAME}-{version}"
    with tempfile.TemporaryDirectory(dir=dist) as temp:
        out = Path(temp)
        def make(suffix, files):
            archive(out / f"{stem}-{suffix}.zip", files)
        complete = tree(FULL)
        make("completa", complete)
        directory = tree(DIRECTORY)
        require(not any(k.endswith((".mjs",".js",".py",".sh","mcp.json")) for k in directory),
                "Código ou MCP inesperado no pacote de diretório")
        make("anthropic", directory)
        make("openai", skills_only(directory))
        server = tree(ROOT / "mcp")
        for package in (server, tree(ROOT / "desktop")):
            require(package["lira-mcp.mjs"] == complete["scripts/lira-mcp.mjs"], "Servidor divergente")
        npm = shutil.which("npm.cmd") or shutil.which("npm")
        require(npm, "Instale npm com Node.js.")
        run(npm, "pack", "--ignore-scripts", "--pack-destination", str(out), cwd=ROOT / "mcp")
        tgz = out / (stem + ".tgz")
        with tarfile.open(tgz) as tar:
            require(set(tar.getnames()) == {"package/" + k for k in server if k != "server.json"},
                    "Conteúdo npm inesperado")
            require(tar.extractfile("package/lira-mcp.mjs").read().replace(b"\r\n",b"\n") ==
                    server["lira-mcp.mjs"], "Código npm divergente")
        make("mcp", {**server, tgz.name: tgz.read_bytes()})
        bundle = out / (stem + ".mcpb")
        archive(bundle, tree(ROOT / "desktop"))
        make("desktop", {bundle.name:bundle.read_bytes(), "README.md":read(ROOT/"desktop/README.md").encode()})
        hashes = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
                         for p in sorted(out.iterdir()))
        (out / "SHA256SUMS.txt").write_text(hashes, encoding="ascii", newline="\n")
        final = dist / ("v" + version)
        final.mkdir(exist_ok=True)
        require(not (set(p.name for p in final.iterdir()) - set(p.name for p in out.iterdir())),
                "Pasta de saída com arquivos não reconhecidos.")
        for p in out.iterdir():
            p.replace(final / p.name)
        print(f"Distribuições verificadas em {final}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--versao", help="Nova versão numérica")
    parser.add_argument("--nota", help="Resumo para o histórico")
    parser.add_argument("--verificar", action="store_true", help="Testa sem gerar pacotes")
    args = parser.parse_args()
    current = read(VERSION).strip()
    if args.versao:
        require(not args.verificar, "Use --verificar separadamente.")
        change(current, args.versao, args.nota)
        current = args.versao
    check(current)
    if not args.verificar:
        pack(current)
        run(sys.executable, "tests/distribuicao.py")
