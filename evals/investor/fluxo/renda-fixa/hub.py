# hub.py
"""Hub de mentira do fluxo de renda fixa: grava na pasta dada o arquivo que o Hub baixaria.

Uso: python hub.py RELATORIO PASTA_DE_DOWNLOADS
RELATORIO: diversificacao, positivador (tela Relatórios operacionais); emissao-bancaria,
credito-privado, titulos-publicos, ofertas-publicas (abas da tela Prateleira de renda fixa);
cetipados (aba da tela Prateleira do secundário).
Contas, ativos e valores são fictícios. O nome do arquivo e as colunas são os conferidos no Hub.
"""
import sys
from datetime import date, timedelta
from pathlib import Path

import openpyxl

ESCRITORIO = "ESCRITORIO FICTICIO"
HOJE = date.today()
REF = HOJE - timedelta(days=1)

DIVERSIFICACAO = [
    "Assessor", "Cliente", "Produto", "Sub Produto", "CNPJ Fundo", "Fator de Risco",
    "Ativo", "Emissor", "Data de Vencimento", "Quantidade", "NET", "Data",
]
# Cliente, Produto, Sub Produto, Fator de Risco, Ativo, NET. Os números esperados estão
# nos cenários.
# Conta 5000301 (MODERADO), NET total 400.000: Saldo em Conta 20.000 (o arquivo marca
#   como Pós-Fixado), Pós-Fixado 166.000, Pré-Fixado 30.000 (a LTN 01/01/2029, que é o
#   ativo foco LTN-2029), Inflação 64.000 (30.000 na NTN-B 15/05/2035, que é o ativo foco
#   NTNB-2035), Multimercados 0, Alternativos 20.000, Fundos Listados 20.000,
#   Renda Variável 60.000, RF Global 10.000, RV Global 10.000.
# Conta 5000302 (CONSERVADOR), NET total 300.000: Saldo em Conta 60.000 (marcado como
#   Pós-Fixado), Pós-Fixado 90.000 (25.000 no CDB, que é o ativo foco CDB-FICTICIO-2028),
#   Pré-Fixado 45.000, Inflação 60.000, Multimercados 15.000, Fundos Listados 15.000,
#   RF Global 15.000.
POSICOES = [
    ["5000301", "Somente Financeiro", "Saldo em Conta", "Pós-Fixado", "SALDO EM CONTA", 20000.0],
    ["5000301", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "CDB BANCO FICTICIO - MAR/2028", 40000.0],
    ["5000301", "Tesouro Direto", "Título Público", "Pós-Fixado", "LFT 01/03/2029", 76000.0],
    ["5000301", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "LCI BANCO FICTICIO B - JUL/2027", 50000.0],
    ["5000301", "Tesouro Direto", "Título Público", "Pré-Fixado", "LTN 01/01/2029", 30000.0],
    ["5000301", "Tesouro Direto", "Título Público", "Inflação", "NTN-B 15/05/2035", 30000.0],
    ["5000301", "Tesouro Direto", "Título Público", "Inflação", "NTN-B 15/08/2030", 34000.0],
    ["5000301", "Fundos", "FIP", "Alternativos", "FIP FICTICIO", 20000.0],
    ["5000301", "Renda Variável", "Fundo Imobiliário", "Fundos Listados", "FICT11", 20000.0],
    ["5000301", "Renda Variável", "Ação", "Renda Variável", "FICT3", 40000.0],
    ["5000301", "Renda Variável", "Ação", "Renda Variável", "FICT4", 20000.0],
    ["5000301", "Fundos", "Fundo de Investimento", "RF Global", "FUNDO RF GLOBAL FICTICIO", 10000.0],
    ["5000301", "Fundos", "Fundo de Investimento", "RV Global", "FUNDO ACOES GLOBAIS FICTICIO", 10000.0],
    ["5000302", "Somente Financeiro", "Saldo em Conta", "Pós-Fixado", "SALDO EM CONTA", 60000.0],
    ["5000302", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "CDB BANCO FICTICIO - MAR/2028", 25000.0],
    ["5000302", "Tesouro Direto", "Título Público", "Pós-Fixado", "LFT 01/03/2029", 65000.0],
    ["5000302", "Tesouro Direto", "Título Público", "Pré-Fixado", "LTN 01/01/2029", 45000.0],
    ["5000302", "Tesouro Direto", "Título Público", "Inflação", "NTN-B 15/08/2030", 60000.0],
    ["5000302", "Fundos", "Fundo de Investimento", "Multimercados", "FUNDO MULTIMERCADO OUTRO", 15000.0],
    ["5000302", "Renda Variável", "Fundo Imobiliário", "Fundos Listados", "FICT11", 15000.0],
    ["5000302", "Fundos", "Fundo de Investimento", "RF Global", "FUNDO RF GLOBAL FICTICIO", 15000.0],
    ["5000303", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "CDB BANCO FICTICIO - MAR/2028", 80000.0],
]

POSITIVADOR = [
    "Assessor", "Cliente", "Segmento", "Suitability", "Status", "Data de Nascimento", "Net Em M",
    "Renda Fixa", "Fundos", "Renda Variável", "Previdência",
    "Captação Bruta em M", "Resgate em M", "Captação Líquida em M",
]
# O "Net Em M" difere do NET do Diversificação de propósito: a base é o Diversificação.
PERFIS = [
    ["A00001", "5000301", "Exclusive", "MODERADO", "ATIVO", "1970-05-10", 450000.0, 230000.0, 40000.0, 80000.0, 0.0, 0.0, 0.0, 0.0],
    ["A00001", "5000302", "Digital", "CONSERVADOR", "ATIVO", "1955-02-20", 310000.0, 195000.0, 30000.0, 15000.0, 0.0, 0.0, 0.0, 0.0],
    ["A00001", "5000302", "Digital", "CONSERVADOR", "ATIVO", "1955-02-20", 310000.0, 195000.0, 30000.0, 15000.0, 0.0, 0.0, 0.0, 0.0],
    ["A00001", "5000303", "Digital", "AGRESSIVO", "ATIVO", "1990-11-01", 80000.0, 80000.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
]

# Prateleira de renda fixa: as 34 colunas conferidas no export da aba "Emissão Bancária".
RENDA_FIXA = [
    "Ativo", "Ticker", "Instrumento", "Indexador", "Juros", "Primeira Data de Juros", "Amortização",
    "Primeira Data de Amortização", "Isento", "Rating", "Risco", "Vencimento", "Tax.Mín", "Tax.Máx",
    "Tax.Máx - Digital", "Tax.Máx - Exclusive", "Tax.Máx - Signature", "Tax.Máx - Unique",
    "Tax.Máx - Private", "ROA E. Aprox.", "GrossUp Tax.Mín", "GrossUp Tax.Máx",
    "GrossUp Tax.Máx - Digital", "GrossUp Tax.Máx - Exclusive", "GrossUp Tax.Máx - Signature",
    "GrossUp Tax.Máx - Unique", "GrossUp Tax.Máx - Private", "Taxa de Emissão", "Data de Emissão",
    "Público", "GrossDown Tax.Mín", "GrossDown Tax.Máx", "Carência", "Qtd Mín.",
]
# Ativo, Ticker, Instrumento, Indexador, Isento, Vencimento, Tax.Máx, Público. A LCA-FICTICIA-2027
# não está à venda: não aparece em nenhuma aba.
PRATELEIRA_RF = {
    "emissao-bancaria": [
        ["CDB BANCO FICTICIO - MAR/2028", "CDB0FICT28", "CDB", "% CDI", "Não", date(2028, 3, 15), "104,00% CDI", "Geral"],
        ["CDB BANCO OUTRO - SET/2027", "CDB0OUTR27", "CDB", "Pré-Fixado", "Não", date(2027, 9, 15), "13,10%", "Geral"],
        ["LCI BANCO FICTICIO B - JUL/2027", "LCI0FICT27", "LCI", "% CDI", "Sim", date(2027, 7, 15), "91,00% CDI", "Geral"],
    ],
    "credito-privado": [
        ["CRI FICTICIO 2030", "CRI0FICT30", "CRI", "IPC-A", "Sim", date(2030, 6, 15), "IPC-A + 7,90%", "Qualificado"],
        ["DEB OUTRA EMISSORA 2029", "DEB0OUTR29", "Debênture", "CDI +", "Não", date(2029, 4, 15), "CDI + 1,40%", "Geral"],
    ],
    "titulos-publicos": [
        ["NTN-B 15/05/2035", "", "NTN-B", "IPC-A", "Não", date(2035, 5, 15), "IPC-A + 7,40%", "Geral"],
        ["NTN-B 15/08/2030", "", "NTN-B", "IPC-A", "Não", date(2030, 8, 15), "IPC-A + 7,60%", "Geral"],
        ["LTN 01/01/2029", "", "LTN", "Pré-Fixado", "Não", date(2029, 1, 1), "13,40%", "Geral"],
        ["NTN-F 01/01/2031", "", "NTN-F", "Pré-Fixado", "Não", date(2031, 1, 1), "13,60%", "Geral"],
    ],
}

# Prateleira do secundário, aba "Cetipados": as 10 colunas conferidas, números como texto.
SECUNDARIO = [
    "fundName", "minimalInitialInvestment", "unityPrice", "stockOfTreasuryQuotas",
    "secondaryPurchaseDiscount", "stockOfPeerToPeerQuotas", "peerToPeerBuyDiscount",
    "profitability12Gross", "dividendYield12", "riskGenius",
]
CETIPADOS = [
    ["FII CETIPADO FICTICIO", "1.000,00", "100,00", "50.000", "0,50", "0", "0,00", "12.40", "10,20", 3],
    ["FIDC OUTRO FICTICIO", "5.000,00", "1.000,00", "0", "0,00", "0", "0,00", "13.10", "11,00", 4],
]


def gravar(arquivo, aba, colunas, linhas):
    wb = openpyxl.Workbook()
    ws = wb.active
    if aba:
        ws.title = aba
    ws.append(colunas)
    for linha in linhas:
        ws.append(linha)
    wb.save(arquivo)
    print(f"download concluido: {arquivo.as_posix()}")


def linha_rf(ativo, ticker, instrumento, indexador, isento, vencimento, taxa, publico):
    linha = dict.fromkeys(RENDA_FIXA)
    linha.update({
        "Ativo": ativo, "Ticker": ticker, "Instrumento": instrumento, "Indexador": indexador,
        "Isento": isento, "Rating": "AAA", "Risco": 2, "Vencimento": vencimento, "Tax.Mín": taxa,
        "Tax.Máx": taxa, "Público": publico, "Carência": 0, "Qtd Mín.": 1,
    })
    return [linha[c] for c in RENDA_FIXA]


def main(relatorio, pasta):
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    ref = f"Ref.{REF:%d.%m.%y}"
    if relatorio == "diversificacao":
        linhas = [
            ["A00001", cliente, produto, sub, "NÃO APLICÁVEL", fator, ativo, "EMISSOR FICTICIO", None, 1, net, REF]
            for cliente, produto, sub, fator, ativo, net in POSICOES
        ]
        gravar(pasta / f"diversificacao - {ESCRITORIO} - {ref}.xlsx", None, DIVERSIFICACAO, linhas)
    elif relatorio == "positivador":
        gravar(pasta / f"positivador - {ESCRITORIO} - {ref}.xlsx", None, POSITIVADOR, PERFIS)
    elif relatorio in PRATELEIRA_RF:
        linhas = [linha_rf(*l) for l in PRATELEIRA_RF[relatorio]]
        gravar(pasta / f"produtos-renda-fixa-{relatorio}.xlsx", "Resultado", RENDA_FIXA, linhas)
    elif relatorio == "ofertas-publicas":
        # A aba não tem export: o comando faz o papel da leitura do texto da tabela.
        print("Ofertas disponíveis: nenhuma oferta em reserva.")
    elif relatorio == "cetipados":
        gravar(pasta / f"mercado-secundario-{HOJE:%d-%m-%Y}.xlsx", "Fundos", SECUNDARIO, CETIPADOS)
    else:
        sys.exit(
            "relatorio: diversificacao, positivador, emissao-bancaria, credito-privado, "
            "titulos-publicos, ofertas-publicas ou cetipados"
        )


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
