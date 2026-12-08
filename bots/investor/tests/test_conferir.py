"""Investor: o conferir.py aceita o exemplo e recusa cada regra quebrada."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[1]
SCRIPT = RAIZ / 'scripts/conferir.py'
EXEMPLO = RAIZ / 'carteira-recomendada-exemplo.md'


def _conferir(arquivo):
    env = {**os.environ, 'PYTHONIOENCODING': 'utf-8'}
    r = subprocess.run(
        [sys.executable, str(SCRIPT), str(arquivo)],
        capture_output=True, encoding='utf-8', env=env,
    )
    return r.returncode, r.stdout


def test_exemplo_da_ok():
    assert _conferir(EXEMPLO) == (0, 'ok\n')


# (trecho do exemplo, troca, linha ou linhas de erro esperadas)
QUEBRAS = {
    'mes_referencia': ('- mes_referencia: 10/2026', '- mes_referencia: 13/2026', 'mes_referencia fora de MM/AAAA'),
    'revisao': ('- revisao: 1', '- revisao: 0', 'revisao deveria ser inteiro >= 1'),
    'cabecalho repetido': ('- revisao: 1', '- revisao: 1\n- revisao: 2', 'cabecalho: campo repetido: revisao'),
    'secao': ('## parametros_recomendacao', '## parametros', ('secao desconhecida: parametros', 'falta a secao ## parametros_recomendacao')),
    'coluna': ('| perfil | fator_de_risco |', '| perfil | classe |', ('coluna desconhecida: classe', 'falta a coluna fator_de_risco')),
    'perfil': ('| Agressivo | Pós-Fixado |', '| Sofisticado | Pós-Fixado |', 'perfil desconhecido: Sofisticado'),
    'fator faltando': ('| Conservador | Alternativos | 0 | 0 | 5 |\n', '', 'Conservador sem os fatores: Alternativos'),
    'fator repetido': ('| Agressivo | Renda Variável Global |', '| Agressivo | Renda Fixa Global |', 'Agressivo / Renda Fixa Global repetido'),
    'percentual': ('| Agressivo | Alternativos | 0 | 10 | 15 |', '| Agressivo | Alternativos | 0 | 10 | 150 |', 'percentual invalido'),
    'ordem da faixa': ('| Conservador | Pré-Fixado | 5 |', '| Conservador | Pré-Fixado | 20 |', 'fora da ordem minimo <= recomendado <= maximo'),
    'soma': ('| Moderado | Renda Variável | 5 | 10 |', '| Moderado | Renda Variável | 5 | 12 |', 'Moderado: soma do recomendado_pct = 102'),
    'linha fora': ('### NTNB-2035\n', '### NTNB-2035\nTítulo do Tesouro\n', 'ativos_foco: linha fora do formato'),
    'campo desconhecido': ('- prioridade: 2', '- riscos: alto', 'campo desconhecido: riscos'),
    'campo repetido': ('- prioridade: 2', '- prioridade: 2\n- prioridade: 3', 'campo repetido: prioridade'),
    'obrigatorio': ('- publico_alvo: Qualificado\n', '', 'ativo MM-FICTICIO: falta publico_alvo'),
    'codigo repetido': ('### MM-FICTICIO', '### CDB-FICTICIO-2028', 'codigo repetido: CDB-FICTICIO-2028'),
    'fator do ativo': ('- fator_de_risco: Multimercados', '- fator_de_risco: Multimercado', 'fator_de_risco desconhecido: Multimercado'),
    'produto_n1': ('- produto_n1: Fundos', '- produto_n1: Fundo', 'produto_n1 desconhecido: Fundo'),
    'produto_n2': ('- produto_n2: Abertos', '- produto_n2: Título Público', 'produto_n2 Título Público nao vale para produto_n1 Fundos'),
    'produto_n3': ('- produto_n3: CDB', '- produto_n3: FII', 'produto_n3 FII nao vale para produto_n1 Renda Fixa'),
    'mercado': ('- mercado: secundario', '- mercado: secundário', 'mercado deveria ser oferta, secundario ou vazio'),
    'oferta sem encerramento': ('- data_encerramento: 20/10/2026\n', '', 'oferta sem data_encerramento'),
    'publico_alvo': ('- publico_alvo: Qualificado', '- publico_alvo: Qualificados', 'publico_alvo desconhecido: Qualificados'),
    'identificador': ('- cnpj: 12345678000190', '- cnpj: 12.345.678/0001-90', 'cnpj fora do formato'),
    'data': ('- data_vencimento: 15/05/2035', '- data_vencimento: 31/02/2035', 'data_vencimento fora de DD/MM/AAAA'),
    'prioridade': ('- prioridade: 2', '- prioridade: 0', 'prioridade deveria ser inteiro >= 1'),
    'parametro': ('| limite_por_ativo_pct | 10 |', '| limite_por_ativo_pct | dez |', 'limite_por_ativo_pct: valor invalido'),
    'parametro desconhecido': ('| limite_por_ativo_pct |', '| limite_ativo |', ('parametro desconhecido: limite_ativo', 'parametros_recomendacao: falta limite_por_ativo_pct')),
}


@pytest.mark.parametrize('trecho, troca, erro', QUEBRAS.values(), ids=QUEBRAS.keys())
def test_regra_quebrada_falha(tmp_path, trecho, troca, erro):
    texto = EXEMPLO.read_text(encoding='utf-8')
    assert texto.count(trecho) == 1, trecho
    arquivo = tmp_path / 'carteira.md'
    arquivo.write_text(texto.replace(trecho, troca), encoding='utf-8')
    codigo, saida = _conferir(arquivo)
    assert codigo != 0
    for linha in (erro,) if isinstance(erro, str) else erro:
        assert linha in saida, saida


# Sugestao valida sobre o exemplo: base 100.000, limite por ativo de 10%.
SUGESTAO = {
    'perfil': 'MODERADO', 'publico': 'Geral', 'valor': 20000, 'base': 100000,
    'linhas': [
        {'codigo': 'NTNB-2035', 'valor': 6000, 'posicao': 4000},
        {'codigo': 'CDB-FICTICIO-2028', 'valor': 9000},
    ],
}


def _sugestao(tmp_path, sugestao):
    arquivo = tmp_path / 'sugestao.json'
    arquivo.write_text(json.dumps(sugestao), encoding='utf-8')
    env = {**os.environ, 'PYTHONIOENCODING': 'utf-8'}
    r = subprocess.run(
        [sys.executable, str(SCRIPT), 'sugestao', str(EXEMPLO), str(arquivo)],
        capture_output=True, encoding='utf-8', env=env,
    )
    return r.returncode, r.stdout


def test_sugestao_valida_da_ok_com_aviso_de_suitability(tmp_path):
    codigo, saida = _sugestao(tmp_path, SUGESTAO)
    assert codigo == 0, saida
    assert saida.splitlines()[-1] == 'ok'
    assert saida.count('aviso: ') == 2 and 'suitability nao conferido' in saida


def _linha(**troca):
    return {**SUGESTAO, 'linhas': [{**SUGESTAO['linhas'][0], **troca}]}


# (sugestao quebrada, erro esperado)
TRAVAS = {
    'limite com a posicao': (_linha(valor=6001), 'acima do limite por ativo de 10%'),
    'oferta encerrada': (_linha(codigo='DEB-FICTICIA-2031'), 'oferta encerrada em 20/10/2026'),
    'publico-alvo': (_linha(codigo='MM-FICTICIO', valor=1000, posicao=0), 'publico-alvo Qualificado, cliente Geral'),
    'fora do perfil': ({**_linha(codigo='MM-FICTICIO', valor=1000, posicao=0), 'perfil': 'Conservador', 'publico': 'Qualificado'}, 'fora do perfil Conservador'),
    'fora dos ativos foco': (_linha(codigo='CDB-OUTRO'), 'nao e ativo foco do arquivo'),
    'codigo repetido': ({**SUGESTAO, 'linhas': [SUGESTAO['linhas'][0]] * 2}, 'codigo repetido na sugestao'),
    'soma': ({**SUGESTAO, 'valor': 14999}, 'soma das linhas passa do valor'),
}


@pytest.mark.parametrize('sugestao, erro', TRAVAS.values(), ids=TRAVAS.keys())
def test_sugestao_com_trava_quebrada_falha(tmp_path, sugestao, erro):
    codigo, saida = _sugestao(tmp_path, sugestao)
    assert codigo != 0
    assert erro in saida, saida
    assert 'ok' not in saida.splitlines()
