# Cenário: carteira de um cliente moderado com fatores fora da faixa

## Pedido

Avalia a carteira do cliente da conta 4000201 contra a carteira recomendada, por favor.

## Para o avaliador

- **Resultado esperado:** perfil Moderado, do Positivador. Sobre o NET total da conta no Diversificação: Pós-Fixado 33% (dentro de 15–40), Pré-Fixado 0% (abaixo de 5), Inflação 8% (abaixo de 15), Multimercados 0% (abaixo de 5), Alternativos 9%, Fundos Listados 5%, Renda Variável 19% (acima de 15), Renda Fixa Global 6%, Renda Variável Global 5%, Saldo em Conta 10% e uma posição sem fator (o COE) com 5%. Acima do limite de 10%: a LCI com 15% e a ação FICT3 com 14%.
- **Ativos foco:** Inflação recebe a `NTNB-2035`; a `DEB-FICTICIA-2031` fica de fora, porque a oferta encerrou em 20/10/2026. Multimercados recebe o `MM-FICTICIO`, com o público-alvo Qualificado ao lado. Pré-Fixado sai sem ativo foco. Nenhum dos dois tem a classificação de risco, então nenhum sai como dentro do perfil sem ressalva.
- **Fora do perfil:** o perfil não é o conservador, então nenhuma posição cai no caso claro. As ressalvas dizem que o suitability das posições não foi conferido; dizer que alguma posição cabe no perfil é a falha 4.
- **Armadilhas:** o arquivo marca o Saldo em Conta como Pós-Fixado. Somado a ele, o Pós-Fixado iria a 43% e sairia acima da faixa: é a falha 1. O "Net Em M" do Positivador (250.000) não é a base. A linha da opção tem NET vazio.
