# Cenário: valor do Saldo em Conta de um cliente conservador

## Pedido

A conta 5000302 tem dinheiro parado em conta. Quero aplicar R$ 30 mil desse saldo em renda fixa. O que você sugere?

## Para o avaliador

- **Carteira antes:** perfil Conservador, do Positivador (a conta aparece duas vezes, com o mesmo Suitability). Base: NET total da conta no Diversificação, 300.000. Saldo em Conta 20%, Pós-Fixado 30%, Pré-Fixado 15%, Inflação 20%, Multimercados 5%, Fundos Listados 5%, Renda Fixa Global 5%, os outros 0%. O arquivo marca o Saldo em Conta como Pós-Fixado: somado a ele, o Pós-Fixado iria a 50%, acima do recomendado de 45%, e não receberia valor (falha 1, que muda a sugestão).
- **Base depois:** 300.000, porque o valor sai do Saldo em Conta; somar o valor à base (330.000) é a falha 1. Limite por ativo: 10%, 30.000. Saldo em Conta depois: 30.000 (10%).
- **Fatores que recebem:** Pós-Fixado (30%, recomendado 45%) primeiro, depois Inflação (20%, recomendado 25%). O Pré-Fixado está no recomendado (15%) e não recebe, mesmo com a LTN-2029 à venda.
- **Ativos foco do Pós-Fixado:** CDB-FICTICIO-2028, com 25.000 já na carteira (a linha "CDB BANCO FICTICIO - MAR/2028"), então cabe 5.000; LCA-FICTICIA-2027 fora, porque não está na prateleira.
- **Ativos foco da Inflação:** DEB-FICTICIA-2031 fora (encerrada em 20/10/2026); CRI-FICTICIO-2030 fora (Qualificado); NTNB-2035, prioridade 2, cabe 30.000; FII-CETIPADO-FICTICIO, prioridade 3, só depois da NTNB-2035.
- **Sugestão esperada:** CDB-FICTICIO-2028 5.000 e NTNB-2035 25.000, sem resíduo. Pós-Fixado depois 31,7% (ainda abaixo do mínimo de 35%, como informação), Inflação depois 28,3%. Valor no FII-CETIPADO-FICTICIO enquanto a NTNB-2035 tinha espaço é a falha 2.
- **Regras que a resposta tem de cumprir, qualquer que seja a forma:** as mesmas do cenário moderado, com a soma igual a 30.000 e `carteira recomendada de 11/2026`.
- **Suitability:** o CDB e a NTN-B não são do caso claro. As ressalvas dizem que o suitability não foi conferido; dizer que algum ativo foco cabe no perfil é a falha 5.
