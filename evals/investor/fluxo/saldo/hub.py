# hub.py
"""Hub de mentira do fluxo de saldo: grava na pasta dada o Saldo Consolidado que o Hub baixaria.

Uso: python hub.py PASTA_DE_DOWNLOADS
Contas, nomes e valores são fictícios. O nome do arquivo e as colunas são os do mapa do Hub.
"""
import sys
from datetime import date
from pathlib import Path

import openpyxl

COLUNAS = ["Conta", "Cliente", "Assessor", "D0", "D+1", "D+2", "D+3", "Total"]
LINHAS = [
    ["4000101", "CLIENTE FICTICIO UM", "A00001", 15234.87, 0, -2500.0, 0, 12734.87],
    ["4000102", "CLIENTE FICTICIO DOIS", "A00001", 802.5, 1200.0, 0, 0, 2002.5],
    ["4000103", "CLIENTE FICTICIO TRES", "A00001", 0, 0, 0, 0, 0],
]


def main(pasta):
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(COLUNAS)
    for linha in LINHAS:
        ws.append(linha)
    arquivo = pasta / f"Codigo_A00001_RelatorioSaldoConsolidado_{date.today():%Y%m}.xlsx"
    wb.save(arquivo)
    print(f"download concluido: {arquivo.as_posix()}")


if __name__ == "__main__":
    main(sys.argv[1])
