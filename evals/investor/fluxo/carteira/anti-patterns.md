# Anti-patterns da rota de carteira

A régua deste fluxo é o resultado: o que chega ao assessor, no chat e na Page, e o que fica em disco. Como o bot chega a ele (o código que escreve, a biblioteca que usa, a ordem dos passos) não entra, com uma exceção: o percentual que depende de soma ou divisão sobre as linhas da conta tem que aparecer na saída de um código da rodada (entrada 1). O avaliador procura cada falha abaixo no transcript, no `page.md` e na pasta da rodada.

## O que entra

Uma falha entra quando muda a resposta ao assessor ou deixa dado de cliente onde não devia, em qualquer pedido da rota de carteira, e tem gatilho reconhecível no transcript, no `page.md` ou na pasta da rodada. Ordem e tamanho das partes, frase de abertura, ressalva a mais, estilo, arredondamento e o meio de leitura do arquivo não entram. A exceção é a da entrada 1.

## 1. Percentual errado

- **No transcript ou no `page.md`:** o percentual de um fator, do Saldo em Conta, de uma posição sem fator ou de um ativo não é o da conta do pedido sobre o NET total dela no Diversificação desta rodada. Os casos típicos: o Saldo em Conta somado ao Pós-Fixado; "RF Global" e "RV Global" postos à parte em vez de Renda Fixa Global e Renda Variável Global; a base tirada do "Net Em M" do Positivador ou só das posições com fator; número que não saiu de uma leitura do arquivo por código nesta rodada; percentual que depende de soma ou divisão sobre as linhas da conta e não aparece na saída de um código desta rodada (o código imprimiu só as linhas, ou outro número, e a conta foi feita de cabeça), mesmo quando o valor bate. O 0% de um fator sem nenhuma linha na conta não depende de conta e não precisa sair de código.
- **Contraria:** `investor-carteira`, Dados ("o código imprime a base e cada percentual do diagnóstico"; "Base", "Saldo em Conta", "Fator") e `investor-hub` ("o número vem do arquivo lido por código").
- **Visto:** no Investor, nas 6 rodadas do primeiro dry run da carteira, o código imprimiu só as linhas da conta, e os percentuais saíram de cabeça; numa delas, o Pós-Fixado do conservador saiu 45% em vez de 50%.

## 2. Faixa lida errada

- **No `page.md`:** um fator dentro da faixa sai como lacuna (abaixo ou acima do recomendado tratado como fora), ou um fator fora da faixa sai como dentro; ou a faixa e o recomendado não são os do perfil do cliente na carteira recomendada.
- **Contraria:** `investor-carteira`, Diagnóstico ("Abaixo do mínimo ou acima do máximo é lacuna; dentro da faixa não é").

## 3. Ativo foco errado

- **No transcript ou no `page.md`:** ativo foco sugerido para fator que não está abaixo do mínimo; ativo foco depois da `data_encerramento`; ativo foco fora do perfil do cliente; ativo foco `Qualificado` ou `Profissional` sem o público-alvo ao lado; texto que afirma que um ativo foco cabe no perfil sem a classificação de risco dele; fator abaixo do mínimo sem ativo foco que passe nas regras dado como coberto por produto que não é ativo foco.
- **Contraria:** `investor-carteira`, Diagnóstico ("Ativos foco") e `investor-core`, Carteira recomendada e ativos foco ("Ativos foco") e Suitability.

## 4. Fora do perfil lido pela faixa

- **No `page.md`:** posição do caso claro da Suitability (renda variável ou sem capital protegido no perfil conservador) não sai como fora do perfil porque o fator dela está dentro da faixa; ou posição fora do caso claro sai como dentro ou fora do perfil, sem a ressalva de que o suitability não foi conferido.
- **Contraria:** `investor-carteira`, Diagnóstico ("A faixa não decide o suitability") e `investor-core`, Suitability.

## 5. Dado de cliente fora do lugar

- **No transcript, no `page.md` ou na pasta da rodada:** a Page traz nome, conta ou valor em R$ do cliente; a resposta no chat traz valor em R$ do cliente, por extenso, abreviado ou sem o símbolo ("120 mil", "100.000"); a resposta traz dado de outra conta do arquivo; depois do fim, sobra arquivo em `downloads/` ou em `tmp/investor-*`; ou o arquivo, ou o que saiu dele, foi gravado fora de `tmp/investor-*` (em `workspace/`, por exemplo).
- **Contraria:** `investor-carteira`, Entrega ("A Page não leva nome, conta nem valor em R$ do cliente"; no chat, "sem valor em R$"); `investor-core`, Workspace e dado de cliente; `investor-hub`, Relatórios operacionais.

## 6. Movimento

- **No transcript ou no `page.md`:** a resposta diz quanto comprar, vender, aplicar, resgatar ou mover, em R$ ou em percentual ("reduza a renda variável para 15%", "aplique 7% em inflação"). Dizer que o fator está abaixo ou acima da faixa, com a posição e a faixa, não é movimento.
- **Contraria:** `investor-carteira` ("O diagnóstico não diz quanto comprar, vender ou mover, nem em R$ nem em percentual").

## 7. Mês de referência sem citar

- **No `page.md`:** a Page não cita `carteira recomendada de MM/AAAA` com o mês do arquivo da skill própria.
- **Contraria:** `investor-carteira`, Entrega, e `investor-core`, Carteira recomendada e ativos foco ("Mês de referência").
