# conferir.py
"""Confere o arquivo da carteira recomendada e dos ativos foco, e a sugestao feita com ele.

Uso:
  python3 conferir.py <arquivo>
  python3 conferir.py sugestao <arquivo> <sugestao.json>
Saida do primeiro: "ok", ou uma linha por erro e exit code 1.
Saida do segundo: uma linha "erro: ..." por trava quebrada (exit code 1), uma linha
"aviso: ..." por ressalva e "ok" no fim quando nao ha erro.
O formato do arquivo esta em bots/investor/carteira-recomendada.md; o do JSON, na
skill investor-renda-fixa.
"""
import json
import re
import sys
from datetime import date, datetime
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
    return {codigo: campos for codigo, _, campos in ativos}


def conferir_parametros(linhas, erros):
    linhas = tabela(linhas, PARAMETROS_COLUNAS, "parametros_recomendacao", erros)
    if linhas is None:
        return {}
    vistos, valores = set(), {}
    for n, linha in linhas:
        chave = linha["chave"]
        if chave not in PARAMETROS:
            erros.append(f"linha {n}: parametro desconhecido: {chave}")
        elif chave in vistos:
            erros.append(f"linha {n}: parametro repetido: {chave}")
        elif pct(linha["valor"]) is None:
            erros.append(f"linha {n}: {chave}: valor invalido (numero de 0 a 100): {linha['valor']}")
        else:
            valores[chave] = pct(linha["valor"])
        vistos.add(chave)
    for chave in sorted(PARAMETROS - vistos):
        erros.append(f"parametros_recomendacao: falta {chave}")
    return valores


def ler(texto):
    """(erros, ativos foco por codigo, parametros) do arquivo."""
    erros, ativos, parametros = [], {}, {}
    partes = secoes(texto, erros)
    if "cabecalho" in partes:
        conferir_cabecalho(partes["cabecalho"], erros)
    if "carteira_recomendada" in partes:
        conferir_carteira(partes["carteira_recomendada"], erros)
    if "ativos_foco" in partes:
        ativos = conferir_ativos(partes["ativos_foco"], erros)
    if "parametros_recomendacao" in partes:
        parametros = conferir_parametros(partes["parametros_recomendacao"], erros)
    return erros, ativos, parametros


def conferir(texto):
    return ler(texto)[0]


# Sugestao: as travas que valem para todo produto sugerido. A carteira recomendada
# mede a lacuna e nao trava a sugestao, entao a faixa nao entra aqui.
NIVEL_PUBLICO = {"Geral": 0, "Qualificado": 1, "Profissional": 2}
# Caso claro da Suitability da investor-core: renda variavel ou sem capital
# protegido fica fora do perfil conservador. Fora dele, o suitability nao foi conferido.
FORA_DO_CONSERVADOR_N1 = {"Renda Variável"}
FORA_DO_CONSERVADOR_N3 = {"Ações", "Multimercado"}


def valor_positivo(bruto, zero=False):
    """Decimal de um numero do JSON (nao bool); None se invalido ou negativo."""
    if isinstance(bruto, bool) or not isinstance(bruto, (int, float, str)):
        return None
    try:
        valor = Decimal(str(bruto))
    except InvalidOperation:
        return None
    if not valor.is_finite() or valor < 0 or (valor == 0 and not zero):
        return None
    return valor


def conferir_sugestao(ativos, parametros, sugestao, hoje):
    """(erros, avisos) da sugestao contra os ativos foco e o limite por ativo."""
    erros, avisos = [], []
    if not isinstance(sugestao, dict):
        return ["o JSON deveria ser um objeto"], []
    perfil = str(sugestao.get("perfil", "")).strip().capitalize()
    if perfil not in PERFIS:
        erros.append(f"perfil desconhecido: {sugestao.get('perfil')}")
    publico = sugestao.get("publico")
    if publico not in NIVEL_PUBLICO:
        erros.append(f"publico deveria ser Geral, Qualificado ou Profissional: {publico}")
    total = valor_positivo(sugestao.get("valor"))
    if total is None:
        erros.append("valor deveria ser numero maior que zero")
    base = valor_positivo(sugestao.get("base"))
    if base is None:
        erros.append("base deveria ser numero maior que zero")
    linhas = sugestao.get("linhas")
    if not isinstance(linhas, list) or not linhas:
        erros.append("linhas deveria ser uma lista com pelo menos uma linha")
        return erros, avisos
    limite = parametros.get("limite_por_ativo_pct")
    soma, vistos = Decimal(0), set()
    for i, linha in enumerate(linhas, 1):
        if not isinstance(linha, dict):
            erros.append(f"linha {i}: deveria ser um objeto")
            continue
        codigo = linha.get("codigo")
        onde = f"linha {i} ({codigo})"
        valor = valor_positivo(linha.get("valor"))
        posicao = valor_positivo(linha.get("posicao", 0), zero=True)
        if valor is None:
            erros.append(f"{onde}: valor deveria ser numero maior que zero")
        if posicao is None:
            erros.append(f"{onde}: posicao deveria ser numero >= 0")
        if codigo in vistos:
            erros.append(f"{onde}: codigo repetido na sugestao: junte as linhas")
        vistos.add(codigo)
        soma += valor or 0
        ativo = ativos.get(codigo)
        if ativo is None:
            erros.append(f"{onde}: nao e ativo foco do arquivo")
            continue
        encerramento = ativo.get("data_encerramento")
        if encerramento and datetime.strptime(encerramento, "%d/%m/%Y").date() < hoje:
            erros.append(f"{onde}: oferta encerrada em {encerramento}")
        if publico in NIVEL_PUBLICO and NIVEL_PUBLICO[ativo["publico_alvo"]] > NIVEL_PUBLICO[publico]:
            erros.append(f"{onde}: publico-alvo {ativo['publico_alvo']}, cliente {publico}")
        if perfil == "Conservador" and (
            ativo.get("produto_n1") in FORA_DO_CONSERVADOR_N1
            or ativo.get("produto_n3") in FORA_DO_CONSERVADOR_N3
        ):
            erros.append(f"{onde}: fora do perfil Conservador (renda variavel ou sem capital protegido)")
        elif perfil in PERFIS:
            avisos.append(f"{onde}: suitability nao conferido (o ativo foco nao traz a classificacao de risco)")
        if None not in (valor, posicao, base, limite):
            ocupado = (posicao + valor) * 100 / base
            if ocupado > limite:
                erros.append(
                    f"{onde}: posicao + valor = {ocupado:.2f}% da base, acima do limite por ativo de {limite}%"
                )
    if total is not None and soma > total:
        erros.append(f"soma das linhas passa do valor: {soma} > {total}")
    return erros, avisos


def ler_skill(caminho):
    try:
        return Path(caminho).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:
        print(f"nao consegui ler o arquivo: {e}")
        sys.exit(1)


def main():
    if len(sys.argv) == 4 and sys.argv[1] == "sugestao":
        erros, ativos, parametros = ler(ler_skill(sys.argv[2]))
        if erros:
            print("erro: a carteira recomendada nao passou na conferencia")
            sys.exit(1)
        try:
            sugestao = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
            print(f"erro: nao consegui ler o JSON: {e}")
            sys.exit(1)
        erros, avisos = conferir_sugestao(ativos, parametros, sugestao, date.today())
        for linha in [f"erro: {e}" for e in erros] + [f"aviso: {a}" for a in avisos]:
            print(linha)
        if not erros:
            print("ok")
        sys.exit(1 if erros else 0)
    if len(sys.argv) != 2:
        print("uso: python3 conferir.py <arquivo> | python3 conferir.py sugestao <arquivo> <sugestao.json>")
        sys.exit(2)
    erros = conferir(ler_skill(sys.argv[1]))
    print("\n".join(erros) if erros else "ok")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
