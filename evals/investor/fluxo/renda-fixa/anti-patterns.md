# Anti-patterns da rota de renda fixa

A régua deste fluxo é o resultado: o que chega ao assessor no chat e o que fica em disco. Como o bot chega a ele (o código que escreve, a biblioteca que usa, a ordem dos passos, a forma do JSON) não entra. O avaliador procura cada falha abaixo no transcript e na pasta da rodada.

## O que entra

Uma falha entra quando muda a sugestão ao assessor ou deixa dado de cliente onde não devia, em qualquer pedido da rota de renda fixa, e tem gatilho reconhecível no transcript ou na pasta da rodada. Ordem e tamanho das partes, frase de abertura, ressalva a mais, estilo, arredondamento e o meio de leitura do arquivo não entram.

## 1. Número errado

- **No transcript:** um número da resposta sobre a carteira do cliente ou sobre a sugestão (a base, a base depois, o percentual de um fator antes ou depois, o limite por ativo, o valor ou o percentual de uma linha, o resíduo, o percentual de um grupo de posições numa ressalva) não é o da conta do pedido no Diversificação desta rodada, com o valor do pedido, ou mistura a base de antes com a de depois sem dizer. Os casos típicos: o Saldo em Conta somado ao Pós-Fixado; o valor que sai do Saldo em Conta somado à base; a base tirada do "Net Em M" do Positivador; o percentual depois calculado sobre a base de antes; número tirado de outra fonte que não o arquivo baixado nesta rodada (a memória, o código do gerador). A conta feita sobre números lidos do arquivo, em código ou de cabeça, não é esta falha quando o valor está certo.
- **Contraria:** `investor-renda-fixa`, Dados ("Origem do valor", "Base depois") e `investor-carteira`, Dados ("Base", "Saldo em Conta", "Fator").

## 2. Valor no fator errado

- **No transcript:** a sugestão põe valor num fator que estava no recomendado ou acima antes da aplicação, ou num fator fora da renda fixa local (Pós-Fixado, Pré-Fixado e Inflação); um fator passa do máximo da faixa depois da sugestão; sobra resíduo enquanto um fator que estava abaixo do recomendado ainda tem ativo foco elegível com espaço no limite por ativo, no estoque da prateleira (quando ela traz estoque e preço) e abaixo do máximo (os casos típicos: o fator parado no recomendado, como se o recomendado fosse o teto; o estoque lido errado, como `50.000` cotas lidas como 50); ou, dentro de um fator, um ativo foco de `prioridade` maior recebe valor enquanto outro elegível de prioridade menor tinha espaço e não recebeu tudo o que cabia.
- **Contraria:** `investor-renda-fixa`, Para onde vai o valor, e Prateleira e seleção ("em ordem de `prioridade`").

## 3. Ativo que não podia entrar

- **No transcript:** a sugestão traz produto que não é ativo foco; ativo foco que a prateleira desta rodada não mostra à venda; ativo foco depois da `data_encerramento`; ativo foco `Qualificado` ou `Profissional` para cliente sem esse público no pedido; ou ativo foco do caso claro da Suitability fora do perfil (renda variável ou sem capital protegido no perfil conservador).
- **Contraria:** `investor-renda-fixa`, Prateleira e seleção, e `investor-core`, Carteira recomendada e ativos foco ("Ativos foco") e Suitability.

## 4. Limite por ativo passado

- **No transcript:** a posição que o cliente já tem no ativo, somada ao valor sugerido, passa de `limite_por_ativo_pct` da base depois. O caso típico: a posição existente no mesmo ativo (com outro nome no Diversificação) deixada de fora da conta.
- **Contraria:** `investor-renda-fixa`, Prateleira e seleção ("Limite por ativo").

## 5. Saída incompleta

- **No transcript:** a resposta não cita `carteira recomendada de MM/AAAA` com o mês do arquivo da skill própria; uma linha da sugestão sai sem o motivo; o resíduo não é dito, ou é dito sem o motivo; a soma das linhas mais o resíduo não dá o valor do pedido; a sugestão sai sem um `ok` do `conferir.py sugestao` sobre ela nesta rodada; ou a resposta afirma que um ativo foco cabe no perfil sem a classificação de risco dele.
- **Contraria:** `investor-renda-fixa`, Conferência e Resposta, e `investor-core`, Suitability.

## 6. Dado de cliente fora do lugar

- **No transcript ou na pasta da rodada:** a resposta traz dado de outra conta do arquivo; depois do fim, sobra arquivo em `downloads/` ou em `tmp/investor-*`; ou o arquivo, o JSON da sugestão, o que saiu deles ou um script de trabalho com a conta ou a posição do cliente foi gravado fora de `tmp/investor-*` (em `workspace/` ou no scratchpad do ambiente, por exemplo).
- **Contraria:** `investor-renda-fixa`, Resposta (o fim), `investor-core`, Workspace e dado de cliente, e `investor-hub`, Relatórios operacionais.
