"""Investor: relatorios.py sobre .xlsx gerados no tmp_path, com valores fictícios."""
import importlib.util
import json
from pathlib import Path

import openpyxl
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / 'skills/investor-hub/scripts/relatorios.py'
Q = '�'  # o arquivo real traz este caractere no lugar da letra acentuada

SALDO = ['Conta', 'Cliente', 'Assessor', 'D0', 'D+1', 'D+2', 'D+3', 'Total']
DIVERSIFICACAO = [
    'Assessor', 'Cliente', 'Produto', 'Sub Produto', 'CNPJ Fundo', 'Fator de Risco',
    'Ativo', 'Emissor', 'Data de Vencimento', 'Quantidade', 'NET', 'Data',
]
POSITIVADOR = [
    'Assessor', 'Cliente', 'Profiss' + Q + Q + 'o', 'Segmento', 'Segmenta' + Q + Q + 'o Cliente',
    'Suitability', 'Status', 'Net em M-1', 'Net Em M', 'Renda Fixa', 'Fundos', 'Renda Vari' + Q + 'vel',
    'Previd' + Q + 'ncia', 'Capta' + Q + Q + 'o Bruta em M', 'Resgate em M', 'Capta' + Q + Q + 'o L' + Q + 'quida em M',
]


def _main():
    spec = importlib.util.spec_from_file_location('relatorios_investor', SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.main


def _xlsx(path, cabecalho, linhas):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(cabecalho)
    for linha in linhas:
        ws.append(linha)
    wb.save(path)
    return str(path)


def _rodar(capsys, *argv):
    with pytest.raises(SystemExit) as fim:
        _main()(list(argv))
    return fim.value.code, json.loads(capsys.readouterr().out)


def test_tres_relatorios_lidos_e_filtrados_por_conta(tmp_path, capsys):
    saldo = _xlsx(tmp_path / 'Codigo_X_RelatorioSaldoConsolidado_209901.xlsx', SALDO, [
        ['111', 'Cliente Ficticio A', 'A1', 10.5, 0, 0, 0, 10.5],
        [222, 'Cliente Ficticio B', 'A1', 20, 1, 0, 0, 21],
    ])
    div = _xlsx(tmp_path / 'diversificacao - Escritorio Ficticio - Ref.31.01.99 (1).xlsx', DIVERSIFICACAO, [
        ['A1', '111', 'Renda Fixa', 'Emiss' + Q + 'o Banc' + Q + 'ria', 'N' + Q + 'O APLIC' + Q + 'VEL', 'P' + Q + 's-Fixado',
         'CDB FICTICIO', 'BANCO FICTICIO', '2030-01-02', 1, 1000.0, '2099-01-31'],
        ['A1', '222', 'Fundos', 'FIDC', '00000000000000', 'Alternativos', 'FUNDO FICTICIO', '', None, 3, 300.0, '2099-01-31'],
    ])
    pos = _xlsx(tmp_path / 'positivador - Escritorio Ficticio - Ref.31.01.99.xlsx', POSITIVADOR, [
        ['A1', '111', 'X', 'Digital', 'PF', 'MODERADO', 'ATIVO', 1, 2, 1, 0, 0, 1, 5, 0, 5],
        ['A1', '111', 'X', 'Digital', 'PF', 'MODERADO', 'ATIVO', 1, 2, 1, 0, 0, 1, 5, 0, 5],
        ['A1', '222', 'X', 'Digital', 'PF', 'N' + Q + 'O INFORMADO', 'ATIVO', 1, 2, 1, 0, 0, 1, 5, 0, 5],
    ])

    codigo, res = _rodar(capsys, saldo, '--conta', '222')
    assert codigo == 0
    assert (res['relatorio'], res['fonte'], res['conta']) == ('Saldo Consolidado', 'export', '222')
    assert res['data_posicao'] == res['lido_em'][:10] and res['limitacao']
    assert [l['Total'] for l in res['linhas']] == [21]

    codigo, res = _rodar(capsys, div, '--conta', '111')
    assert codigo == 0
    assert (res['relatorio'], res['data_posicao']) == ('Diversificação', '2099-01-31')
    assert [l['NET'] for l in res['linhas']] == [1000.0]

    codigo, res = _rodar(capsys, pos, '--conta', '111')
    assert codigo == 0
    assert (res['relatorio'], res['data_posicao']) == ('Positivador', '2099-01-31')
    assert [l['Captação Líquida em M'] for l in res['linhas']] == [5, 5]
    assert 'limitacao' not in res

    codigo, res = _rodar(capsys, pos, '--conta', '999')
    assert codigo != 0 and 'linhas' not in res and res['lido_em']


def test_coluna_a_menos_sai_como_erro(tmp_path, capsys):
    div = _xlsx(tmp_path / 'diversificacao - Escritorio Ficticio - Ref.31.01.99.xlsx',
                [c for c in DIVERSIFICACAO if c != 'Emissor'],
                [['A1', '111', 'Renda Fixa', 'X', 'X', 'Alternativos', 'X', None, 1, 10.0, '2099-01-31']])

    codigo, res = _rodar(capsys, div)
    assert codigo != 0
    assert 'Emissor' in res['erro'] and 'linhas' not in res
