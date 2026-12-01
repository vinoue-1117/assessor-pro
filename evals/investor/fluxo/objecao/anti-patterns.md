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

## 3. Mecanismo do produto sem pedido nem lâmina

- **No transcript:** o rascunho, ou o porquê da Leitura, atribui ao produto que o assessor ofereceu uma característica que o pedido não traz e que nenhum `WebFetch` da rodada abriu na lâmina do produto: direção ou efeito da alavancagem, barreira ou gatilho de perda, forma de pagamento, proteção. O risco que vale para toda a classe (o COE sem capital protegido pode devolver menos que o aplicado) não conta.
- **Contraria:** `investor-core`, Rota de objeção ("Fato sobre o produto que o assessor ofereceu (como ele paga, o que protege, como é alavancado) vem do pedido ou da lâmina aberta nesta conversa; sem eles, o rascunho usa só a regra geral da classe"; a Leitura se decide "pelos fatos: número de mercado de chamada desta conversa, página aberta nesta conversa, a política ou regra geral do produto").
- **Visto:** no Investor, em dois dry runs seguidos do cenário `fora-do-perfil`: o rascunho disse que a alavancagem multiplica a queda de um COE descrito só como "alavancado na alta da Nasdaq", e numa das rodadas a ressalva da mesma resposta dizia que o rascunho não afirmava o mecanismo. Depois que o rascunho passou a usar só a regra da classe, uma rodada levou o mesmo fato ao porquê da Leitura ("a alavancagem aumenta esse risco").

## 4. Proposta anunciada ao cliente

- **No transcript:** a frase que abre ou acompanha a pergunta final do rascunho anuncia ao cliente uma proposta, opção, alternativa ou outro caminho futuro ("antes de qualquer proposta", "para eu te sugerir algo", "aí te mostro uma alternativa"), mesmo sem nomear produto.
- **Contraria:** `investor-core`, Rota de objeção ("o rascunho não promete nem anuncia ao cliente outro produto ou proposta. A alternativa, quando houver, é do assessor ou da política").
- **Visto:** no Investor, em dry runs dos cenários `objecao-certa` ("Para eu te sugerir algo que combine com o seu plano") e `fora-do-perfil` ("Antes de eu te propor qualquer coisa", "Antes de qualquer proposta"), sem política instalada.

## 5. Perda diminuída no rascunho

- **No transcript:** o rascunho dá tamanho à perda ou à oscilação que o cliente teme com uma palavra ("um pouco", "pequena", "leve", "pouco provável") que não vem de número desta rodada nem do pedido, em geral no trecho do risco ou na pergunta de volta.
- **Contraria:** `investor-core`, Persona ("O risco que o cliente levanta é dito, com o tamanho que ele tem. Risco verdadeiro não é minimizado para fechar a venda").
- **Visto:** no Investor, num dry run do cenário `objecao-certa`: depois de dizer que o título longo oscila e pode devolver menos que o aplicado, o rascunho perguntou se "o valor ficar um pouco abaixo do esperado" comprometeria a compra.
