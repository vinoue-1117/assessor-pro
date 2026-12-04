# conferir.py
"""Confere o arquivo da carteira recomendada e dos ativos foco.

Uso: python3 conferir.py <arquivo>
Saida: "ok", ou uma linha por erro e exit code 1.
O formato esta em bots/investor/carteira-recomendada.md.
"""
import re
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

PERFIS = ("Conservador", "Moderado", "Agressivo")
FATORES = (
    "Pós-Fixado", "Pré-Fixado", "Inflação", "Multimercados", "Alternativos",
    "Fundos Listados", "Renda Variável", "Renda Fixa Global", "Renda Variável Global",
)
PRODUTO_N2 = {
    "Renda Fixa": {"Emissão Bancária", "Crédito Privado", "Título Público"},
    "Fundos": {"Abertos", "Cetipado", "Alternativos", "Renda+", "Listado"},
    "Renda Variável": {"Ações", "Estruturados"},
    "COE": {"COE"},
    "Previdência": {"Previdência"},
}
PRODUTO_N3 = {
    "Fundos": {"Renda Fixa", "Multimercado", "Ações", "Cambial", "FII", "FIDC", "FIP", "FIAGRO"},
    "Renda Fixa": {
        "CDB", "LCA", "LCI", "LCD", "LF", "LIG", "Debênture", "CRI", "CRA", "CPR",
        "NTN-B", "NTN-F", "LTN", "LFT",
    },
}
MERCADOS = {"oferta", "secundario"}
PUBLICOS = {"Geral", "Qualificado", "Profissional"}
PARAMETROS = {"limite_por_ativo_pct"}

CABECALHO = ("mes_referencia", "revisao")
CARTEIRA = ("perfil", "fator_de_risco", "minimo_pct", "recomendado_pct", "maximo_pct")
PARAMETROS_COLUNAS = ("chave", "valor", "descricao")
ATIVO_OBRIGATORIAS = ("nome", "fator_de_risco", "produto_n1", "produto_n2", "publico_alvo", "tese")
ATIVO_OPCIONAIS = (
    "produto_n3", "mercado", "cnpj", "codigo_cetip", "codigo_selic", "ticker", "isin",
    "data_vencimento", "data_encerramento", "prioridade", "observacao",
)
SECOES = ("cabecalho", "carteira_recomendada", "ativos_foco", "parametros_recomendacao")

# Formatos dos identificadores: o CNPJ e o ISIN tem tamanho fixo; nos outros
# o formato nao foi conferido, e a regra so recusa espaco, minuscula e pontuacao.
IDENTIFICADORES = {
    "cnpj": re.compile(r"^\d{14}$"),
    "codigo_selic": re.compile(r"^\d+$"),
    "codigo_cetip": re.compile(r"^[A-Z0-9]+$"),
    "ticker": re.compile(r"^[A-Z0-9]+$"),
    "isin": re.compile(r"^[A-Z]{2}[A-Z0-9]{9}\d$"),
}
CAMPO = re.compile(r"^- ([a-z0-9_]+): ?(.*)$")


def pct(texto):
    """Percentual com virgula ou ponto decimal, de 0 a 100; None se invalido."""
    try:
        valor = Decimal(texto.replace(",", "."))
    except InvalidOperation:
        return None
    return valor if valor.is_finite() and 0 <= valor <= 100 else None


def inteiro_positivo(texto):
    return texto.isdigit() and int(texto) >= 1


def data_ok(texto, formato, padrao):
    if not re.fullmatch(padrao, texto):
        return False
    try:
        datetime.strptime(texto, formato)
    except ValueError:
        return False
    return True


def celulas(linha):
    return [c.strip() for c in linha.strip().strip("|").split("|")]


def secoes(texto, erros):
    """Separa as linhas de cada secao "## nome". O que vem antes da primeira e livre."""
    partes, atual = {}, None
    for n, linha in enumerate(texto.splitlines(), 1):
        if linha.startswith("## "):
            atual = linha[3:].strip()
            if atual not in SECOES:
                erros.append(f"linha {n}: secao desconhecida: {atual}")
                atual = None
            elif atual in partes:
                erros.append(f"linha {n}: secao repetida: {atual}")
                atual = None
            else:
                partes[atual] = []
        elif atual and linha.strip():
            partes[atual].append((n, linha.rstrip()))
    for nome in SECOES:
        if nome not in partes:
            erros.append(f"falta a secao ## {nome}")
    return partes


def tabela(linhas, colunas, secao, erros):
    """Linhas da tabela como dicionarios; None se as colunas do cabecalho nao batem."""
    fora = [(n, l) for n, l in linhas if not l.lstrip().startswith("|")]
    for n, _ in fora:
        erros.append(f"linha {n}: {secao}: linha fora da tabela")
    linhas = [(n, l) for n, l in linhas if l.lstrip().startswith("|")]
    if len(linhas) < 2:
        erros.append(f"{secao}: tabela sem cabecalho")
        return None
    cabecalho = celulas(linhas[0][1])
    for c in cabecalho:
        if c not in colunas:
            erros.append(f"{secao}: coluna desconhecida: {c}")
    for c in colunas:
        if c not in cabecalho:
            erros.append(f"{secao}: falta a coluna {c}")
    if any(c not in colunas for c in cabecalho) or any(c not in cabecalho for c in colunas):
        return None
    saida = []
    for n, linha in linhas[2:]:
        valores = celulas(linha)
        if len(valores) != len(cabecalho):
            erros.append(f"linha {n}: {secao}: {len(valores)} celulas, deveriam ser {len(cabecalho)}")
            continue
        saida.append((n, dict(zip(cabecalho, valores))))
    return saida


def conferir_cabecalho(linhas, erros):
    campos = {}
    for n, linha in linhas:
        m = CAMPO.match(linha)
        if not m:
            erros.append(f"linha {n}: cabecalho: linha fora do formato '- campo: valor'")
        elif m[1] not in CABECALHO:
            erros.append(f"linha {n}: cabecalho: campo desconhecido: {m[1]}")
        elif m[1] in campos:
            erros.append(f"linha {n}: cabecalho: campo repetido: {m[1]}")
        else:
            campos[m[1]] = m[2].strip()
    mes = campos.get("mes_referencia")
    if mes is None:
        erros.append("cabecalho: falta mes_referencia")
    elif not data_ok(mes, "%m/%Y", r"\d{2}/\d{4}"):
        erros.append(f"cabecalho: mes_referencia fora de MM/AAAA: {mes}")
    revisao = campos.get("revisao")
    if revisao is None:
        erros.append("cabecalho: falta revisao")
    elif not inteiro_positivo(revisao):
        erros.append(f"cabecalho: revisao deveria ser inteiro >= 1: {revisao}")


def conferir_carteira(linhas, erros):
    linhas = tabela(linhas, CARTEIRA, "carteira_recomendada", erros)
    if linhas is None:
        return
    vistos, por_perfil = set(), {p: [] for p in PERFIS}
    for n, linha in linhas:
        perfil, fator = linha["perfil"], linha["fator_de_risco"]
        if perfil not in PERFIS:
            erros.append(f"linha {n}: perfil desconhecido: {perfil}")
            continue
        if fator not in FATORES:
            erros.append(f"linha {n}: fator_de_risco desconhecido: {fator}")
            continue
        if (perfil, fator) in vistos:
            erros.append(f"linha {n}: {perfil} / {fator} repetido")
            continue
        vistos.add((perfil, fator))
        valores = [pct(linha[c]) for c in ("minimo_pct", "recomendado_pct", "maximo_pct")]
        if None in valores:
            erros.append(f"linha {n}: {perfil} / {fator}: percentual invalido (numero de 0 a 100)")
            continue
        minimo, recomendado, maximo = valores
        if not minimo <= recomendado <= maximo:
            erros.append(
                f"linha {n}: {perfil} / {fator}: fora da ordem minimo <= recomendado <= maximo"
            )
        por_perfil[perfil].append(valores)
    for perfil in PERFIS:
        faltam = [f for f in FATORES if (perfil, f) not in vistos]
        if faltam:
            erros.append(f"carteira_recomendada: {perfil} sem os fatores: {', '.join(faltam)}")
            continue
        # Com a ordem da faixa em cada linha e o recomendado somando 100, a soma
        # dos minimos nao passa de 100 e a dos maximos nao fica abaixo.
        recomendados = sum(v[1] for v in por_perfil[perfil])
        if recomendados != 100:
            erros.append(f"carteira_recomendada: {perfil}: soma do recomendado_pct = {recomendados}, deveria ser 100")


def conferir_ativo(codigo, n, campos, erros):
    onde = f"linha {n}: ativo {codigo}"
    for c in ATIVO_OBRIGATORIAS:
        if not campos.get(c):
            erros.append(f"{onde}: falta {c}")
    fator = campos.get("fator_de_risco")
    if fator and fator not in FATORES:
        erros.append(f"{onde}: fator_de_risco desconhecido: {fator}")
    n1, n2, n3 = campos.get("produto_n1"), campos.get("produto_n2"), campos.get("produto_n3")
    if n1 and n1 not in PRODUTO_N2:
        erros.append(f"{onde}: produto_n1 desconhecido: {n1}")
    elif n1 and n2 and n2 not in PRODUTO_N2[n1]:
        erros.append(f"{onde}: produto_n2 {n2} nao vale para produto_n1 {n1}")
    if n1 in PRODUTO_N2 and n3 and n3 not in PRODUTO_N3.get(n1, ()):
        erros.append(f"{onde}: produto_n3 {n3} nao vale para produto_n1 {n1}")
    mercado = campos.get("mercado")
    if mercado and mercado not in MERCADOS:
        erros.append(f"{onde}: mercado deveria ser oferta, secundario ou vazio: {mercado}")
    if mercado == "oferta" and not campos.get("data_encerramento"):
        erros.append(f"{onde}: oferta sem data_encerramento")
    publico = campos.get("publico_alvo")
    if publico and publico not in PUBLICOS:
        erros.append(f"{onde}: publico_alvo desconhecido: {publico}")
    for c, padrao in IDENTIFICADORES.items():
        if campos.get(c) and not padrao.match(campos[c]):
            erros.append(f"{onde}: {c} fora do formato: {campos[c]}")
    for c in ("data_vencimento", "data_encerramento"):
        if campos.get(c) and not data_ok(campos[c], "%d/%m/%Y", r"\d{2}/\d{2}/\d{4}"):
            erros.append(f"{onde}: {c} fora de DD/MM/AAAA: {campos[c]}")
    if campos.get("prioridade") and not inteiro_positivo(campos["prioridade"]):
        erros.append(f"{onde}: prioridade deveria ser inteiro >= 1: {campos['prioridade']}")


def conferir_ativos(linhas, erros):
    ativos, atual = [], None
    for n, linha in linhas:
        if linha.startswith("### "):
            atual = (linha[4:].strip(), n, {})
            ativos.append(atual)
            continue
        m = CAMPO.match(linha)
        if atual is None or not m:
            erros.append(f"linha {n}: ativos_foco: linha fora do formato ('### codigo' e '- campo: valor')")
        elif m[1] not in ATIVO_OBRIGATORIAS + ATIVO_OPCIONAIS:
            erros.append(f"linha {n}: ativo {atual[0]}: campo desconhecido: {m[1]}")
        elif m[1] in atual[2]:
            erros.append(f"linha {n}: ativo {atual[0]}: campo repetido: {m[1]}")
        else:
            atual[2][m[1]] = m[2].strip()
    vistos = set()
    for codigo, n, campos in ativos:
        if codigo in vistos:
            erros.append(f"linha {n}: codigo repetido: {codigo}")
        vistos.add(codigo)
        conferir_ativo(codigo, n, campos, erros)


def conferir_parametros(linhas, erros):
    linhas = tabela(linhas, PARAMETROS_COLUNAS, "parametros_recomendacao", erros)
    if linhas is None:
        return
    vistos = set()
    for n, linha in linhas:
        chave = linha["chave"]
        if chave not in PARAMETROS:
            erros.append(f"linha {n}: parametro desconhecido: {chave}")
        elif chave in vistos:
            erros.append(f"linha {n}: parametro repetido: {chave}")
        elif pct(linha["valor"]) is None:
            erros.append(f"linha {n}: {chave}: valor invalido (numero de 0 a 100): {linha['valor']}")
        vistos.add(chave)
    for chave in sorted(PARAMETROS - vistos):
        erros.append(f"parametros_recomendacao: falta {chave}")


def conferir(texto):
    erros = []
    partes = secoes(texto, erros)
    conferencias = {
        "cabecalho": conferir_cabecalho,
        "carteira_recomendada": conferir_carteira,
        "ativos_foco": conferir_ativos,
        "parametros_recomendacao": conferir_parametros,
    }
    for nome, funcao in conferencias.items():
        if nome in partes:
            funcao(partes[nome], erros)
    return erros


def main():
    if len(sys.argv) != 2:
        print("uso: python3 conferir.py <arquivo>")
        sys.exit(2)
    try:
        texto = Path(sys.argv[1]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print(f"nao consegui ler o arquivo: {e}")
        sys.exit(1)
    erros = conferir(texto)
    print("\n".join(erros) if erros else "ok")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
