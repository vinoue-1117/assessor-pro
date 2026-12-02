#!/usr/bin/env python3
"""Porta de entrada do repositório: roda em toda PR e antes de cada commit.

Confere que nenhum arquivo de dado está versionado, que toda tela do Hub
citada nas skills do investor existe no mapa, que os ponteiros batem com as
skills e que os testes dos bots passam.

Uso:
  python scripts/check.py
  python scripts/check.py --nomes   (só a recusa de dado, sobre os caminhos lidos da entrada padrão)
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Formatos em que dado de cliente chega (lote, planilha, relatório).
# O repositório é público: nenhum deles entra, nem como amostra de teste.
# A mesma lista está no .gitignore.
DADOS = {
    ".csv", ".tsv", ".pdf", ".xls", ".xlsx", ".xlsm", ".xlsb", ".ods",
    ".zip", ".7z", ".rar",
}

# Skill do investor cita tela do Hub como tela `<nome>`, e o nome é uma
# seção "## " do mapa. Tela que não está no mapa não tem controles listados.
SKILLS_INVESTOR = Path("bots/investor/skills")
MAPA = SKILLS_INVESTOR / "investor-hub/mapa-hub.md"
CITACAO = re.compile(r"tela `([^`]+)`")


def versionados() -> list[str]:
    saida = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True
    ).stdout
    return [p for p in saida.decode("utf-8").split("\0") if p]


def rodar(*args: str) -> None:
    print("+", " ".join(args), flush=True)
    if subprocess.run([sys.executable, *args], cwd=ROOT).returncode != 0:
        sys.exit(1)


def recusar_dados(caminhos: list[str]) -> None:
    dados = [p for p in caminhos if Path(p).suffix.lower() in DADOS]
    if dados:
        print("arquivo de dado versionado, tire do repo:", file=sys.stderr)
        for p in dados:
            print(f"- {p}", file=sys.stderr)
        sys.exit(1)


def telas_fora_do_mapa(raiz: Path) -> list[str]:
    mapa = raiz / MAPA
    telas = set()
    if mapa.is_file():
        telas = {
            linha[3:].strip()
            for linha in mapa.read_text(encoding="utf-8").splitlines()
            if linha.startswith("## ")
        }
    return [
        f"{path.relative_to(raiz).as_posix()}: {nome}"
        for path in sorted((raiz / SKILLS_INVESTOR).rglob("*.md"))
        for nome in CITACAO.findall(path.read_text(encoding="utf-8"))
        if nome not in telas
    ]


def main() -> None:
    if "--nomes" in sys.argv:
        recusar_dados(sys.stdin.read().splitlines())
        print("dados ok")
        return
    recusar_dados(versionados())
    fora = telas_fora_do_mapa(ROOT)
    if fora:
        print(f"tela citada que nao existe em {MAPA.as_posix()}:", file=sys.stderr)
        for item in fora:
            print(f"- {item}", file=sys.stderr)
        sys.exit(1)
    rodar("scripts/gerar-ponteiros.py", "--check")
    # importlib: cada bot nomeia os arquivos de teste sem depender dos outros
    rodar("-m", "pytest", "bots", "tests", "-q", "--import-mode=importlib")
    print("check ok")


if __name__ == "__main__":
    main()
