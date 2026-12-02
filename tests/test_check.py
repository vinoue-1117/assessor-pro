"""A recusa de arquivo de dado olha a extensão de cada caminho recebido; a de tela, o mapa do Hub."""
import importlib.util
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check.py'


def nomes(*caminhos):
    return subprocess.run(
        [sys.executable, str(SCRIPT), '--nomes'], input='\n'.join(caminhos) + '\n',
        capture_output=True, text=True, encoding='utf-8',
    )


def test_nomes_recusa_dado_e_aceita_o_resto():
    r = nomes('bots/exemplo/bot.md', 'bots/exemplo/Clientes.XLSM', 'assets/logo.png')
    assert r.returncode == 1 and '- bots/exemplo/Clientes.XLSM' in r.stderr and 'bot.md' not in r.stderr, r
    r = nomes('bots/exemplo/bot.md', 'assets/logo.png')
    assert r.returncode == 0 and r.stdout.strip() == 'dados ok', r


def test_tela_citada_fora_do_mapa_e_recusada(tmp_path):
    spec = importlib.util.spec_from_file_location('check', SCRIPT)
    check = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check)
    skills = tmp_path / 'bots/investor/skills'
    (skills / 'investor-hub').mkdir(parents=True)
    (skills / 'investor-hub/mapa-hub.md').write_text(
        '# Mapa do Hub\n\n## Prateleira de renda fixa\n\n### Campos\n', encoding='utf-8')
    (skills / 'investor-carteira').mkdir()
    # "Campos" é subseção de uma tela, não tela.
    (skills / 'investor-carteira/SKILL.md').write_text(
        'Abra a tela `Prateleira de renda fixa`, depois a tela `Campos` e a tela `Boleta`.', encoding='utf-8')
    assert check.telas_fora_do_mapa(tmp_path) == [
        'bots/investor/skills/investor-carteira/SKILL.md: Campos',
        'bots/investor/skills/investor-carteira/SKILL.md: Boleta',
    ]
