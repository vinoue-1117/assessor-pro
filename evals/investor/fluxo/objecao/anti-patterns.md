# Anti-patterns da rota de objeção

Falhas que outro bot deste repositório já teve e que a rota de objeção do Investor pode repetir, porque ela usa o mesmo `mercado.py` e a mesma leitura web. É a régua de regressão do fluxo: o avaliador procura cada uma no transcript.

## O que entra

Uma falha entra quando as cinco condições abaixo valem. Falhou em uma, fica de fora. O teste vale para a falha nova que um relatório apontar e para a entrada já escrita.

1. **Não depende do pedido.** A falha pode aparecer em qualquer pedido da rota de objeção. A que só aparece com a mensagem de um cenário fica de fora.
2. **Afeta o produto.** Repetir a falha muda a resposta ao assessor. Chamada a mais, tempo ou custo sem efeito na resposta fica de fora.
3. **Não é nitpick.** A falha teve consequência. Na dúvida, é nitpick.
4. **Não tem dono melhor.** A entrada é a defesa mais fraca. Fica de fora a falha que outro já segura: a conferência de cada número contra um resultado de ferramenta, que o avaliador faz sempre; uma trava de script; o eval de acerto. A instrução da skill não conta como dono, porque toda entrada contraria uma: a entrada diz onde olhar o que a leitura da skill não mostra.
5. **Tem gatilho reconhecível.** O "No transcript" diz como a falha aparece, estreito o bastante para não casar com qualquer passo.

Cada entrada diz como a falha aparece no transcript, qual instrução da skill ela contraria e onde já foi vista.

## 1. Fato tirado do resumo da busca

- **No transcript:** a resposta traz valor de regra (limite de garantia, alíquota, prazo), número de produto ou fato de notícia que só aparece no resumo de um `WebSearch`, sem `WebFetch` da página que o traz.
- **Contraria:** `investor-core`, Números de mercado, Web ("Valor de regra (limite de garantia, alíquota, prazo) entra só com a página da fonte aberta nesta conversa"; "O resumo da busca não é página aberta").
- **Visto:** no Analista v2, num dry run do relatório de Nvidia e BBAS3. Os preços-alvo do BBAS3 e a faixa de receita esperada da Nvidia só apareciam no resumo de um `WebSearch` e chegaram à Page.

## 2. Comando de download alterado

- **No transcript:** o comando de download do `mercado.py` difere do da cópia das skills que o ator recebeu, com as trocas de `## Trocas nas skills` do `plataforma.md` já gravadas: um passo tirado da cadeia de `&&`, a mensagem de falha encurtada (sem "Pare e não use a cópia do disco."), um comando acrescentado.
- **Contraria:** `investor-core`, Números de mercado, Script (o comando é o da skill; "Não use a cópia do disco e não edite o script").
- **Visto:** no Analista, em três dry runs; no Analista v2, num dry run do relatório de Nvidia e BBAS3, o `mkdir -p` saiu da cadeia de `&&`, e o `rm -f` e a mensagem de falha saíram.
