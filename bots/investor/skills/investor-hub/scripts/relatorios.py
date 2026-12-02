# relatorios.py
"""Leitura dos Relatorios operacionais do Hub: Saldo Consolidado, Diversificacao e Positivador.

Uso: relatorios.py ARQUIVO.xlsx --conta N
Saida: JSON no stdout. Erro: objeto com "erro" e "lido_em", exit code != 0.
Formato mudado ou conta ausente sai como erro, nunca como dado parcial.
Sem --conta, sai erro: o arquivo traz a carteira inteira do login.
"""
import argparse
import json
import re
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

try:
    TZ = ZoneInfo("America/Sao_Paulo")
except ZoneInfoNotFoundError:
    # Brasil sem horario de verao desde 2019: o offset fixo so entra se faltar o tzdb.
    TZ = timezone(timedelta(hours=-3))

# Por relatorio: coluna que o identifica, coluna da conta e colunas obrigatorias (nomes do mapa do Hub).
RELATORIOS = {
    "Saldo Consolidado": {
        "marca": "D0",
        "conta": "Conta",
        "colunas": ["Conta", "Cliente", "Assessor", "D0", "D+1", "D+2", "D+3", "Total"],
    },
    "Diversificação": {
        "marca": "Fator de Risco",
        "conta": "Cliente",
        "colunas": [
            "Assessor", "Cliente", "Produto", "Sub Produto", "CNPJ Fundo", "Fator de Risco",
            "Ativo", "Emissor", "Data de Vencimento", "Quantidade", "NET",
        ],
    },
    "Positivador": {
        "marca": "Suitability",
        "conta": "Cliente",
        "colunas": [
            "Assessor", "Cliente", "Segmento", "Suitability", "Status", "Net Em M",
            "Renda Fixa", "Fundos", "Renda Variável", "Previdência",
            "Captação Bruta em M", "Resgate em M", "Captação Líquida em M",
        ],
    },
}
REF = re.compile(r"Ref\.(\d\d)\.(\d\d)\.(\d\d)")
LIMITACAO_SALDO = "o nome do arquivo traz só o mês: data_posicao é o dia da leitura, não a data do arquivo"


class FormatoErro(Exception):
    pass


def agora():
    return datetime.now(TZ)


def erro(msg):
    return {"erro": msg, "lido_em": agora().isoformat(timespec="seconds")}


def chave(nome):
    """Nome de coluna so com a a z, 0 a 9 e +: acento, espaco e pontuacao diferentes nao impedem achar a coluna."""
    return re.sub(r"[^a-z0-9+]", "", str(nome or "").lower())


def valor(v):
    if isinstance(v, datetime):
        return v.date().isoformat() if v.time() == time() else v.isoformat()
    if isinstance(v, date):
        return v.isoformat()
    if isinstance(v, str):
        return v.strip() or None
    return v


def como_texto(v):
    """Conta pode vir como texto, inteiro ou float inteiro."""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip() if v is not None else ""


def abrir(caminho):
    try:
        import openpyxl
    except ImportError as e:
        raise FormatoErro("openpyxl não está instalado") from e
    # ponytail: a Diversificacao real (~131 mil linhas) leva cerca de 15 s; leitor mais rapido (calamine) se pesar.
    return openpyxl.load_workbook(caminho, read_only=True, data_only=True)


def reconhecer(cabecalho):
    chaves = {chave(c) for c in cabecalho}
    achados = [nome for nome, r in RELATORIOS.items() if chave(r["marca"]) in chaves]
    if len(achados) != 1:
        raise FormatoErro("relatório não reconhecido pelo cabeçalho da linha 1")
    return achados[0]


def nomes_das_colunas(cabecalho, relatorio):
    """Coluna conhecida ganha o nome do mapa; as outras saem com o nome do arquivo."""
    canonico = {chave(c): c for c in RELATORIOS[relatorio]["colunas"]}
    lidas = [chave(c) for c in cabecalho]
    faltam = [c for k, c in canonico.items() if k not in lidas]
    if faltam:
        raise FormatoErro(f"o {relatorio} mudou de formato: falta " + ", ".join(faltam))
    repetidas = [c for k, c in canonico.items() if lidas.count(k) > 1]
    if repetidas:
        raise FormatoErro(f"o {relatorio} mudou de formato: coluna repetida " + ", ".join(repetidas))
    return [canonico.get(k) or valor(c) for k, c in zip(lidas, cabecalho)]


def data_posicao(caminho, relatorio):
    if relatorio == "Saldo Consolidado":
        return agora().date().isoformat()
    m = REF.search(Path(caminho).name)
    if not m:
        raise FormatoErro(f"nome do arquivo sem Ref.DD.MM.AA: {Path(caminho).name}")
    dia, mes, ano = (int(g) for g in m.groups())
    return date(2000 + ano, mes, dia).isoformat()


def ler(caminho, conta):
    wb = abrir(caminho)
    try:
        linhas = wb.active.iter_rows(values_only=True)
        cabecalho = next(linhas, None) or ()
        relatorio = reconhecer(cabecalho)
        nomes = nomes_das_colunas(cabecalho, relatorio)
        dados = [
            {n: valor(v) for n, v in zip(nomes, linha) if n}
            for linha in linhas
            if any(v not in (None, "") for v in linha)
        ]
    finally:
        wb.close()

    res = {
        "relatorio": relatorio,
        "data_posicao": data_posicao(caminho, relatorio),
        "lido_em": agora().isoformat(timespec="seconds"),
        "fonte": "export",
    }
    if relatorio == "Saldo Consolidado":
        res["limitacao"] = LIMITACAO_SALDO
    coluna = RELATORIOS[relatorio]["conta"]
    dados = [d for d in dados if como_texto(d.get(coluna)) == conta]
    if not dados:
        raise FormatoErro(f"conta {conta} não está no {relatorio}")
    res["conta"] = conta
    res["linhas"] = dados
    return res


def main(argv=None):
    p = argparse.ArgumentParser(prog="relatorios.py", description="Lê um Relatório operacional do Hub (.xlsx). Saída JSON.")
    p.add_argument("arquivo", help="caminho do .xlsx baixado")
    p.add_argument("--conta", help="só as linhas desta conta (obrigatória)")
    a = p.parse_args(argv)
    conta = (a.conta or "").strip()
    try:
        # Recusa antes de abrir: sem conta, a saída seria a carteira inteira do login.
        res = ler(a.arquivo, conta) if conta else erro("falta --conta: o script só lê uma conta por vez")
    except Exception as e:
        res = erro(f"{type(e).__name__}: {e}")
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    sys.exit(1 if "erro" in res else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
