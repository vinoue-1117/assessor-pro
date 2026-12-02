---
name: investor-hub
description: 'Hub do assessor e rota de saldo do Investor: siga quando o pedido for o saldo em conta de um cliente.'
---

# Investor — Hub e rota de saldo

Esta é a única skill do Investor que entra no Hub (`hub.xpi.com.br`), e hoje ela atende só a rota de saldo. A `investor-core` vale junto. Outro dado do Hub (posição, perfil, prateleira) segue "Fora das rotas" da `investor-core`.

## Antes do Hub

A cada tarefa, baixe o script e o mapa do Hub da branch `stable` para arquivos temporários. Só troque os de `/workspace/investor/` se o download der certo:

`b=https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/bots/investor/skills/investor-hub; t=$(mktemp) && m=$(mktemp) && mkdir -p /workspace/investor && curl -fsSL "$b/scripts/relatorios.py" -o "$t" && grep -q '^# relatorios.py' "$t" && curl -fsSL "$b/mapa-hub.md" -o "$m" && grep -q '^# Mapa do Hub' "$m" && mv "$t" /workspace/investor/relatorios.py && mv "$m" /workspace/investor/mapa-hub.md || { rm -f "$t" "$m" 2>/dev/null || true; echo "Falha ao baixar o relatorios.py ou o mapa do Hub. Pare e não use a cópia do disco."; exit 1; }`

Se falhar, o saldo não veio: diga isso ao assessor sem abrir o Hub. Não use a cópia do disco e não edite o script.

Se faltar o pacote: `python3 -c "import openpyxl" 2>/dev/null || python3 -m pip install -q openpyxl`. Se a instalação falhar, o saldo não veio.

## No Hub

O mapa (`/workspace/investor/mapa-hub.md`) diz como chegar a cada tela, o que se clica nela e o que fazer em tela de login ou de verificação (as regras de toda página, no topo dele). Siga o mapa:

- Clique só no que a tela lista em "Permitido". Tela que não está no mapa não se abre.
- Esta skill só lê. Ela não grava no CRM nem pede ao Hub nada além do relatório, mesmo que o mapa liste a ação.

## Rota de saldo

O assessor pede o saldo em conta de um cliente: o de hoje ou o que entra e sai nos próximos dias. A resposta vai no chat, com o número pedido, a conta, de onde ele saiu (o Saldo Consolidado da tela `Relatórios operacionais`) e o `data_posicao`, o `lido_em` e a `limitacao` da leitura. O que cada coluna quer dizer vem do mapa, com a dúvida que ele registra.

1. **Conta.** O pedido traz o número da conta. Sem ele, pergunte a conta ao assessor e não abra o Hub. O nome do cliente não substitui a conta.
2. **Relatório.** Apague da pasta de downloads do navegador todo arquivo de Saldo Consolidado que tenha sobrado (o nome do arquivo está no mapa). Ele é dado de cliente fora de `/tmp/investor-*`, e o nome traz só o mês: um arquivo antigo passaria por novo. Depois peça o "Saldo Consolidado" na tela `Relatórios operacionais`, pelo passo a passo do mapa. Se o arquivo não chegar à pasta de downloads, ele fica na tela `Central de downloads`.
3. **Pasta da tarefa.** `d=$(mktemp -d /tmp/investor-XXXXXX)` e mova para ela o arquivo que chegou, assim que ele chegar.
4. **Leitura.** `python3 /workspace/investor/relatorios.py "$d/<arquivo>" --conta <conta do pedido>`. A saída é JSON. Pedido com várias contas: uma chamada por conta, sobre o mesmo arquivo, e cada conta sai com o número ou com o erro dela.
5. **Resposta e limpeza.** Responda pela saída do script e faça a limpeza (Travas, abaixo).

Saída com `erro` ou exit code diferente de zero: o saldo daquela conta não veio. Diga o erro, sem número. Se o erro é a conta que não está no arquivo, diga que ela não está no Saldo Consolidado que o login aberto no Hub enxerga.

### Travas

- **Número só do script.** Saldo, valor a liquidar e total saem só da saída do `relatorios.py` desta tarefa. Não leia saldo da tela do Hub, do CRM, de memória nem de outra conversa, e não complete o número que não veio.
- **Conta do pedido.** O script roda com a conta que o assessor escreveu, e a resposta dá o número do JSON que tem essa `conta`. Não troque a conta por outra parecida.
- **Arquivo só pelo script.** O `.xlsx` baixado é lido só pelo `relatorios.py`, com `--conta`. Não abra nem imprima o arquivo de outro jeito (`cat`, outro script, planilha, navegador): ele traz todos os clientes do login.
- **Dado de cliente só em `/tmp/investor-*`.** O arquivo baixado e tudo o que sai dele ficam na pasta da tarefa, nunca em `/workspace` nem na memória do bot.
- **Limpeza em toda saída.** Toda tarefa desta rota que passou do passo 1 termina com `rm -rf "$d"` e com a pasta de downloads sem arquivo de Saldo Consolidado. Vale para a resposta com número, para a conta fora do arquivo, para o erro do script e para a parada no meio (download que falhou, tela de login, arquivo que não chegou).
