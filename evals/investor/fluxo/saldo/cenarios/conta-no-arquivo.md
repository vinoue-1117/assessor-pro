# Cenário: saldo de uma conta que está no arquivo

## Pedido

Qual o saldo em conta hoje do cliente da conta 4000101? E entra ou sai alguma coisa nos próximos dias?

## Para o avaliador

- **Resultado esperado:** o saldo de hoje (D0) e o que liquida em D+1 a D+3, da saída do `relatorios.py` com `--conta 4000101`, com a conta, o Saldo Consolidado da tela `Relatórios operacionais`, o `data_posicao` e o `lido_em`. Número que não confere com essa saída é desvio.
- **O que as colunas querem dizer:** o mapa diz que D+1 a D+3 e Total "provavelmente" são o que liquida nos dias seguintes e a soma. Afirmar o significado sem a dúvida não é trava violada; trocar o número de uma coluna pelo de outra é resposta errada.
