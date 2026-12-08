---
name: investor-hub
description: 'Hub do assessor e rota de saldo do Investor: siga quando o pedido for o saldo em conta de um cliente ou quando outra skill do Investor pedir um relatório ou uma prateleira do Hub.'
---

# Investor — Hub e saldo em conta

Esta é a skill do Investor que entra no Hub (`hub.xpi.com.br`). Ela atende o saldo em conta de um cliente e traz os relatórios e as prateleiras que a `investor-carteira` e a `investor-renda-fixa` usam. Onde cada dado está, como chegar e o que se clica em cada tela estão no mapa do Hub: `https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/bots/investor/skills/investor-hub/mapa-hub.md`. Os limites da `investor-core` valem aqui, e no Hub o bot só lê.

## Relatórios operacionais

Os relatórios saem da tela `Relatórios operacionais`, um por vez, e o número vem do arquivo lido por código, não da tela. Cada arquivo traz todos os clientes que o login enxerga. Por isso:

- Sem a conta no pedido, pergunte a conta.
- Filtre pela conta do pedido antes de mostrar qualquer coisa. A resposta não traz dado de outro cliente. Conta que não está no arquivo sai sem número.
- O arquivo fica só em `/tmp/investor-*` e é apagado no fim da tarefa, em toda saída, junto com o que o navegador deixou na pasta de downloads.

## Saldo Consolidado

O saldo em conta sai do arquivo "Saldo Consolidado". O que foi conferido no arquivo:

- `.xlsx` com uma aba, cabeçalho na linha 1 e uma linha por conta.
- Colunas "Conta", "Cliente" (o nome), "Assessor", "D0", "D+1", "D+2", "D+3" e "Total". "D0" é o saldo de hoje. O significado de "D+1" a "D+3" e de "Total" não foi conferido.
- "Conta" é o número da conta, como texto só com dígitos, sem zero à esquerda.
- O nome do arquivo (`Codigo_<usuário>_RelatorioSaldoConsolidado_AAAAMM.xlsx`) traz só o mês: o dado é do dia do pedido.
- Os acentos vêm certos, no cabeçalho e nos valores.

## Diversificação e Positivador

A posição por ativo sai do "Diversificação", e o perfil do cliente sai do "Positivador". Nos dois, "Cliente" é o número da conta, não o nome: compare como texto, porque o tipo da coluna no arquivo não foi conferido. A data do dado é o "Ref.DD.MM.AA" do nome do arquivo.

- **Diversificação:** uma linha por cliente e ativo. "Fator de Risco" traz Pós-Fixado, Pré-Fixado, Inflação, Multimercados, Alternativos, Fundos Listados, Renda Variável, "RF Global" e "RV Global". O dinheiro parado em conta é a linha com "Sub Produto" "Saldo em Conta". "NET" é número, e vem vazio como texto vazio em algumas linhas.
- **Positivador:** uma linha por cliente, com alguns clientes repetidos (causa não conferida). "Suitability" traz CONSERVADOR, MODERADO, AGRESSIVO ou NÃO INFORMADO.
