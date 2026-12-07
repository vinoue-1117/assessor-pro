---
name: investor-carteira
description: 'Avaliação da carteira de um cliente contra a carteira recomendada e os ativos foco: siga quando o pedido for avaliar, revisar ou comparar a carteira de um cliente.'
---

# Investor — carteira do cliente contra a carteira recomendada

O assessor pede a avaliação da carteira de um cliente. A resposta é um diagnóstico, numa Page: os fatores de risco fora da faixa da carteira recomendada do perfil do cliente, os ativos fora do perfil, os ativos acima do limite por ativo e os ativos foco que cobrem os fatores abaixo da faixa. O diagnóstico não diz quanto comprar, vender ou mover, nem em R$ nem em percentual. Aplicar um valor em renda fixa é outro pedido, da skill `investor-renda-fixa`.

As travas da `investor-core` valem aqui.

## Antes de ler a carteira

- Sem a conta no pedido, pergunte a conta.
- A comparação depende da skill da carteira recomendada e dos ativos foco, conferida como a `investor-core` manda (Carteira recomendada e ativos foco). Sem ela, sem o `ok` do `conferir.py` ou sem o arquivo dela no Shell, diga isso numa linha e não leia a carteira.

## Dados

A posição sai do relatório "Diversificação", e o perfil sai do "Positivador". Os dois vêm da tela `Relatórios operacionais`, pela `investor-hub`, que diz o que se sabe de cada arquivo e o que fazer com ele. As contas rodam em Python, sobre o arquivo filtrado pela conta e sobre a skill da carteira recomendada: o código imprime a base e cada percentual do diagnóstico, e a Page usa os números dessa saída. Percentual feito de cabeça, a partir das linhas impressas, não entra.

- **Perfil:** é o "Suitability" do Positivador, que corresponde ao `perfil` da carteira recomendada pelo nome, sem diferença de maiúscula. "NÃO INFORMADO", um valor que não é perfil da carteira recomendada ou linhas da conta com valores diferentes: diga o que o arquivo traz e pergunte ao assessor, sem comparar.
- **Base:** o NET total da conta no Diversificação, com todas as linhas da conta. Todo percentual desta skill é sobre essa base.
- **Saldo em Conta:** a linha cujo "Sub Produto" é "Saldo em Conta" entra na base sem fator, qualquer que seja o "Fator de Risco" dela no arquivo. Ela aparece como a parte disponível para cobrir os fatores abaixo da faixa.
- **Fator:** é o "Fator de Risco" da linha. "RF Global" é Renda Fixa Global, e "RV Global" é Renda Variável Global. A linha sem fator, ou com fator que não é um dos 9, entra na base e aparece à parte, com o percentual.

## Diagnóstico

- **Fatores:** para cada um dos 9 fatores do perfil, o percentual da carteira contra o `minimo_pct`, o `recomendado_pct` e o `maximo_pct`. Abaixo do mínimo ou acima do máximo é lacuna; dentro da faixa não é, por mais longe do recomendado que esteja. O recomendado aparece como informação.
- **Fora do perfil:** cada posição passa pela Suitability da `investor-core`, com o que o Diversificação diz dela ("Produto", "Sub Produto", "Fator de Risco", "Ativo"). A faixa não decide o suitability: posição fora do perfil continua fora mesmo com o fator dentro da faixa. O arquivo não traz a classificação de risco, então fora do caso claro as ressalvas dizem que o suitability das posições não foi conferido.
- **Concentração:** o ativo cuja soma das linhas passa de `limite_por_ativo_pct` da base, com o percentual dele. O Saldo em Conta não é ativo.
- **Ativos foco:** para cada fator abaixo do mínimo, os ativos foco desse fator, em ordem de `prioridade`, com as regras da `investor-core` (Suitability, `data_encerramento`, `publico_alvo`). Fator abaixo do mínimo sem ativo foco que passe nessas regras sai como "sem ativo foco". Fator dentro da faixa ou acima do máximo não recebe ativo foco.

## Entrega

A avaliação sai numa Page, pela skill `canvas`. A Page não leva nome, conta nem valor em R$ do cliente: só o perfil, as datas e os percentuais. O título traz o mês de referência, o perfil e a data do Diversificação: `Carteira x carteira recomendada de MM/AAAA, perfil <perfil>, posição de DD/MM/AAAA`.

A Page tem quatro partes, nesta ordem, e depois as fontes e as ressalvas:

1. Os 9 fatores (posição, mínimo, recomendado, máximo e se está dentro ou fora da faixa), com o Saldo em Conta e as posições sem fator em linhas próprias.
2. Os ativos fora do perfil.
3. Os ativos acima do limite por ativo, com o percentual e o limite.
4. Os ativos foco para os fatores abaixo da faixa, com o argumento e o risco da `tese` de cada um.

Parte sem item diz que não há. As fontes citam a `carteira recomendada de MM/AAAA` e a data de cada relatório lido.

No chat vão a conta, o link da Page e uma linha com a conclusão, sem valor em R$.
