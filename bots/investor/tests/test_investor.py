"""Investor: os downloads da investor-core seguem o do Analista v2."""
import re
from pathlib import Path

BOTS = Path(__file__).resolve().parents[2]
COMANDO = re.compile(r'`(b=https://raw\.githubusercontent\.com/[^`]+)`')
BASE = re.compile(r'^b=https://raw\.githubusercontent\.com/vinoue-1117/assessor-pro/stable/(\S+);')
CORE = BOTS / 'investor/skills/investor-core/SKILL.md'


def _comando(skill, script):
    achados = [c for c in COMANDO.findall(skill.read_text(encoding='utf-8')) if f'"$b/{script}"' in c]
    assert len(achados) == 1, (skill, script)
    return achados[0]


def test_download_do_mercado_e_o_do_analista():
    analista = _comando(BOTS / 'analista-v2/skills/analista-v2-mercado/SKILL.md', 'mercado.py')
    investor = _comando(CORE, 'mercado.py')
    assert investor == analista.replace('/workspace/analista-v2', '/workspace/investor')


def test_download_do_conferir_e_o_do_mercado_com_outro_script():
    mercado = _comando(CORE, 'mercado.py')
    conferir = _comando(CORE, 'conferir.py')
    pasta = BASE.match(conferir)[1]
    assert conferir == mercado.replace(BASE.match(mercado)[1], pasta).replace('mercado.py', 'conferir.py')
    script = BOTS.parent / pasta / 'conferir.py'
    assert script.read_text(encoding='utf-8').splitlines()[0] == '# conferir.py'
