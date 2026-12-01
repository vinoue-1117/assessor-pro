"""Investor: o download do mercado.py segue o do Analista v2."""
import re
from pathlib import Path

BOTS = Path(__file__).resolve().parents[2]
COMANDO = re.compile(r'`(b=https://raw\.githubusercontent\.com/[^`]+)`')


def _comando(skill):
    achados = COMANDO.findall(skill.read_text(encoding='utf-8'))
    assert len(achados) == 1, skill
    return achados[0]


def test_download_do_mercado_e_o_do_analista():
    analista = _comando(BOTS / 'analista-v2/skills/analista-v2-mercado/SKILL.md')
    investor = _comando(BOTS / 'investor/skills/investor-core/SKILL.md')
    assert investor == analista.replace('/workspace/analista-v2', '/workspace/investor')
