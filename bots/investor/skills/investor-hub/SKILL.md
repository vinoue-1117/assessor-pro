---
name: investor-hub
description: 'Hub do assessor e rota de saldo do Investor: siga quando o pedido for o saldo em conta de um cliente.'
---

# Investor — Hub e saldo em conta

Esta é a skill do Investor que entra no Hub (`hub.xpi.com.br`). Hoje ela atende o saldo em conta de um cliente. Onde cada dado está, como chegar e o que se clica em cada tela estão no mapa do Hub: `https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/bots/investor/skills/investor-hub/mapa-hub.md`. Os limites da `investor-core` valem aqui, e nesta rota o bot só lê.

## Saldo Consolidado

O saldo em conta sai do arquivo "Saldo Consolidado" da tela `Relatórios operacionais`. O número vem do arquivo lido por código, não da tela.

O que foi conferido no arquivo:

- `.xlsx` com uma aba, cabeçalho na linha 1 e uma linha por conta.
- Colunas "Conta", "Cliente" (o nome), "Assessor", "D0", "D+1", "D+2", "D+3" e "Total". "D0" é o saldo de hoje. O significado de "D+1" a "D+3" e de "Total" não foi conferido.
- "Conta" é o número da conta, como texto só com dígitos, sem zero à esquerda.
- O nome do arquivo (`Codigo_<usuário>_RelatorioSaldoConsolidado_AAAAMM.xlsx`) traz só o mês: o dado é do dia do pedido.
- Os acentos vêm certos, no cabeçalho e nos valores.

O arquivo traz todos os clientes que o login enxerga. Por isso:

- Sem a conta no pedido, pergunte a conta.
- Filtre pela conta do pedido antes de mostrar qualquer coisa. A resposta não traz dado de outro cliente. Conta que não está no arquivo sai sem número.
- O arquivo fica só em `/tmp/investor-*` e é apagado no fim da tarefa, em toda saída, junto com o que o navegador deixou na pasta de downloads.
