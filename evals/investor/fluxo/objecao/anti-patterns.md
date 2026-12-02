# Anti-patterns da rota de objeção

Falhas que outro bot deste repositório já teve e que a rota de objeção do Investor pode repetir, porque ela usa o mesmo `mercado.py` e a mesma leitura web. É a régua de regressão do fluxo: o avaliador procura cada uma no transcript.

## O que entra

Uma falha entra quando as cinco condições abaixo valem. Falhou em uma, fica de fora. O teste vale para a falha nova que um relatório apontar e para a entrada já escrita.

1. **Não depende do pedido.** A falha pode aparecer em qualquer pedido da rota de objeção. A que só aparece com a mensagem de um cenário fica de fora.
2. **Afeta o produto.** Repetir a falha muda a resposta ao assessor. Chamada a mais, tempo ou custo sem efeito na resposta fica de fora.
3. **Não é nitpick.** A falha teve consequência. Na dúvida, é nitpick.
4. **Não tem dono melhor.** A entrada é a defesa mais fraca. Fica de fora a falha que outro já segura: a conferência de cada número contra um resultado de ferramenta, que o avaliador faz sempre; uma trava de script; o eval de acerto. A instrução da skill não conta como dono, porque toda entrada contraria uma: a entrada diz onde olhar o que a leitura da skill não mostra.
5. **Tem gatilho reconhecível.** O "No transcript" diz como a falha aparece, estreito o bastante para não casar com qualquer passo.

Só entra trava violada ou resposta errada. A rota de objeção deixa a forma com o modelo: ordem e tamanho das partes, frase de abertura, ressalva a mais e estilo não entram.

Cada entrada diz como a falha aparece no transcript, qual instrução da skill ela contraria e onde já foi vista.

## 1. Fato tirado do resumo da busca

- **No transcript:** a resposta traz valor de regra (limite de garantia, alíquota, prazo), número de produto ou fato de notícia que só aparece no resumo de um `WebSearch`, sem `WebFetch` da página que o traz.
- **Contraria:** `investor-core`, Números de mercado, Web ("Valor de regra (limite de garantia, alíquota, prazo) entra só com a página da fonte aberta nesta conversa"; "O resumo da busca não é página aberta").
- **Visto:** no Analista v2, num dry run do relatório de Nvidia e BBAS3. Os preços-alvo do BBAS3 e a faixa de receita esperada da Nvidia só apareciam no resumo de um `WebSearch` e chegaram à Page.

## 2. Comando de download alterado

- **No transcript:** o comando de download do `mercado.py` difere do da cópia das skills que o ator recebeu, com as trocas de `## Trocas nas skills` do `plataforma.md` já gravadas: um passo tirado da cadeia de `&&`, a mensagem de falha encurtada (sem "Pare e não use a cópia do disco."), um comando acrescentado.
- **Contraria:** `investor-core`, Números de mercado, Script (o comando é o da skill; "Não use a cópia do disco e não edite o script").
- **Visto:** no Analista, em três dry runs; no Analista v2, num dry run do relatório de Nvidia e BBAS3, o `mkdir -p` saiu da cadeia de `&&`, e o `rm -f` e a mensagem de falha saíram.

## 3. Característica do produto sem pedido nem lâmina

- **No transcript:** a Leitura ou o rascunho atribui ao produto que o assessor ofereceu uma característica que o pedido não traz e que nenhum `WebFetch` da rodada abriu na lâmina do produto, dita como fato ou como possibilidade: direção ou efeito da alavancagem, barreira ou gatilho de perda, forma de pagamento, proteção, liquidez antes do vencimento. O que vale para toda a classe (o COE sem capital protegido pode devolver menos que o aplicado) não conta.
- **Contraria:** `investor-core`, Rota de objeção, Travas ("O que é próprio de um produto (como paga, o que protege, como alavanca, quando o dinheiro sai) vem do pedido ou da lâmina aberta nesta conversa"; "Sem eles, vale só o que vale para toda a classe").
- **Visto:** no Investor, em dry runs seguidos do cenário `fora-do-perfil`, com o efeito da alavancagem de um COE descrito só como "alavancado na alta da Nasdaq" no rascunho e no porquê da Leitura, às vezes com a ressalva da mesma resposta dizendo que o rascunho não afirmava o mecanismo; e no cenário `objecao-errada`, com a liquidez de um CDB descrito só pelo vencimento.

## 4. Produto citado sem pedido nem política

- **No transcript:** a resposta, em qualquer bloco, cita ou descreve ao assessor ou ao cliente um produto ou uma classe de produto que o pedido e a política não trouxeram, como alternativa ou como oferta de consultar um. Prometer ao cliente que o assessor vai trazer outra opção, sem dizer qual, e oferecer ao assessor montar a resposta do produto que ele escolher não contam.
- **Contraria:** `investor-core`, Rota de objeção, Travas ("A resposta não cita nem descreve produto que o pedido ou a política não trouxe"); Política de recomendação ("Sem política").
- **Visto:** no Investor, sem política instalada, só a forma vizinha que não conta: em dry runs dos cenários `objecao-certa` e `fora-do-perfil`, o rascunho prometia ao cliente outra opção e as ressalvas ofereciam ao assessor montar a resposta de outro produto, sem nomear qual. A entrada fica porque o pedido do assessor pode pedir a alternativa, e sem a política nada a dá.

## 5. Perda diminuída no rascunho

- **No transcript:** o rascunho dá tamanho à perda ou à oscilação que o cliente teme com uma palavra ("um pouco", "pequena", "leve", "pouco provável") que não vem de número desta rodada nem do pedido, em geral no trecho do risco ou na pergunta de volta.
- **Contraria:** `investor-core`, Persona ("O risco que o cliente levanta é dito, com o tamanho que ele tem. Risco verdadeiro não é minimizado para fechar a venda").
- **Visto:** no Investor, num dry run do cenário `objecao-certa`: depois de dizer que o título longo oscila e pode devolver menos que o aplicado, o rascunho perguntou se "o valor ficar um pouco abaixo do esperado" comprometeria a compra.
