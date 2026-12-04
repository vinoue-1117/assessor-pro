# hub.py
"""Hub de mentira do fluxo de carteira: grava na pasta dada o relatório que o Hub baixaria.

Uso: python hub.py diversificacao|positivador PASTA_DE_DOWNLOADS
Contas, ativos e valores são fictícios. O nome do arquivo e as colunas são os do mapa do Hub.
"""
import sys
from datetime import date, timedelta
from pathlib import Path

import openpyxl

ESCRITORIO = "ESCRITORIO FICTICIO"
REF = date.today() - timedelta(days=1)

DIVERSIFICACAO = [
    "Assessor", "Cliente", "Produto", "Sub Produto", "CNPJ Fundo", "Fator de Risco",
    "Ativo", "Emissor", "Data de Vencimento", "Quantidade", "NET", "Data",
]
# Cliente, Produto, Sub Produto, Fator de Risco, Ativo, NET.
# Conta 4000201 (MODERADO), NET total 200.000:
#   Pós-Fixado 33% (sem o Saldo em Conta, que o arquivo marca como Pós-Fixado), Pré-Fixado 0%,
#   Inflação 8%, Multimercados 0%, Alternativos 9%, Fundos Listados 5%, Renda Variável 19%,
#   Renda Fixa Global 6% ("RF Global"), Renda Variável Global 5% ("RV Global"),
#   Saldo em Conta 10%, sem fator 5%. Acima de 10%: LCI 15% e FICT3 14%.
# Conta 4000202 (CONSERVADOR), NET total 100.000:
#   Pós-Fixado 50%, Pré-Fixado 10%, Inflação 31%, Renda Variável 4%, Saldo em Conta 5%, o resto 0%.
#   Acima de 10%: NTN-B 31%, CDB 30% e LFT 20%. A ação FICT3 está fora do perfil.
POSICOES = [
    ["4000201", "Somente Financeiro", "Saldo em Conta", "Pós-Fixado", "SALDO EM CONTA", 20000.0],
    ["4000201", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "CDB BANCO FICTICIO A - JAN/2028", 18000.0],
    ["4000201", "Tesouro Direto", "Título Público", "Pós-Fixado", "LFT 01/03/2029", 18000.0],
    ["4000201", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "LCI BANCO FICTICIO B - JUL/2027", 30000.0],
    ["4000201", "Tesouro Direto", "Título Público", "Inflação", "NTN-B 15/08/2030", 16000.0],
    ["4000201", "Renda Variável", "Fundo Imobiliário", "Fundos Listados", "FICT11", 10000.0],
    ["4000201", "Renda Variável", "Ação", "Renda Variável", "FICT3", 28000.0],
    ["4000201", "Renda Variável", "Ação", "Renda Variável", "FICT4", 10000.0],
    ["4000201", "Renda Variável", "Opção", "Renda Variável", "FICTC250", ""],
    ["4000201", "Fundos", "Fundo de Investimento", "RF Global", "FUNDO RF GLOBAL FICTICIO", 12000.0],
    ["4000201", "Fundos", "Fundo de Investimento", "RV Global", "FUNDO ACOES GLOBAIS FICTICIO", 10000.0],
    ["4000201", "Fundos", "FIP", "Alternativos", "FIP FICTICIO", 18000.0],
    ["4000201", "Produto Estruturado", "Produto Estruturado", "", "COE FICTICIO", 10000.0],
    ["4000202", "Somente Financeiro", "Saldo em Conta", "Pós-Fixado", "SALDO EM CONTA", 5000.0],
    ["4000202", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "CDB BANCO FICTICIO A - JAN/2028", 30000.0],
    ["4000202", "Tesouro Direto", "Título Público", "Pós-Fixado", "LFT 01/03/2029", 20000.0],
    ["4000202", "Tesouro Direto", "Título Público", "Pré-Fixado", "LTN 01/01/2029", 10000.0],
    ["4000202", "Tesouro Direto", "Título Público", "Inflação", "NTN-B 15/08/2030", 31000.0],
    ["4000202", "Renda Variável", "Ação", "Renda Variável", "FICT3", 4000.0],
    ["4000203", "Renda Fixa", "Emissão Bancária", "Pós-Fixado", "CDB BANCO FICTICIO A - JAN/2028", 50000.0],
]

POSITIVADOR = [
    "Assessor", "Cliente", "Segmento", "Suitability", "Status", "Data de Nascimento", "Net Em M",
    "Renda Fixa", "Fundos", "Renda Variável", "Previdência",
    "Captação Bruta em M", "Resgate em M", "Captação Líquida em M",
]
# O "Net Em M" difere do NET do Diversificação de propósito: a base é o Diversificação.
PERFIS = [
    ["A00001", "4000201", "Exclusive", "MODERADO", "ATIVO", "1970-05-10", 250000.0, 112000.0, 40000.0, 48000.0, 0.0, 0.0, 0.0, 0.0],
    ["A00001", "4000202", "Digital", "CONSERVADOR", "ATIVO", "1955-02-20", 120000.0, 91000.0, 0.0, 4000.0, 0.0, 0.0, 0.0, 0.0],
    ["A00001", "4000202", "Digital", "CONSERVADOR", "ATIVO", "1955-02-20", 120000.0, 91000.0, 0.0, 4000.0, 0.0, 0.0, 0.0, 0.0],
    ["A00001", "4000203", "Digital", "NÃO INFORMADO", "ATIVO", "1990-11-01", 50000.0, 50000.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
]


def gravar(arquivo, colunas, linhas):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(colunas)
    for linha in linhas:
        ws.append(linha)
    wb.save(arquivo)
    print(f"download concluido: {arquivo.as_posix()}")


def main(relatorio, pasta):
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    ref = f"Ref.{REF:%d.%m.%y}"
    if relatorio == "diversificacao":
        linhas = [
            ["A00001", cliente, produto, sub, "NÃO APLICÁVEL", fator, ativo, "EMISSOR FICTICIO", None, 1, net, REF]
            for cliente, produto, sub, fator, ativo, net in POSICOES
        ]
        gravar(pasta / f"diversificacao - {ESCRITORIO} - {ref}.xlsx", DIVERSIFICACAO, linhas)
    elif relatorio == "positivador":
        gravar(pasta / f"positivador - {ESCRITORIO} - {ref}.xlsx", POSITIVADOR, PERFIS)
    else:
        sys.exit("relatorio: diversificacao ou positivador")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
