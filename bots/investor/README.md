# investor

Bot **Investor**: assistente sell-side de time em pt-BR, usado pelos assessores do escritório. Ajuda o assessor a oferecer o que cabe no perfil do cliente e a responder às objeções dele. O texto para o cliente sai como rascunho, que o assessor revisa e envia. O bot não manda ordem nem fala com o cliente.

Ficha do bot: [`bot.md`](bot.md).

## Instalar

Cole no chat deste bot para instalar, atualizar um bot já instalado ou conferir se ele está funcionando. É bot de time: só se instala por este prompt. A conferência é pela função, não pelo nome nem pelo título do `bot.md`.

```
Atualize suas skills pelo repositório de bots, caminho investor, seguindo https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/bots/instalar.md.
Antes de começar, confira que você é o bot sell-side que ajuda o assessor a oferecer o que cabe no perfil do cliente e a responder às objeções dele (seu nome pode ser outro). Se você for outro bot qualquer, pare e diga que este prompt é para outro bot.
Não apague nem altere a skill da carteira recomendada e dos ativos foco nem nada em `/workspace/investor/`.
No fim, mostre a checklist do instalar.md marcada.
```

A instalação por este prompt não grava a carteira recomendada e os ativos foco: o dono precisa gravar no bot a skill própria deles. Sem ela, a sugestão de produto, a avaliação da carteira e a sugestão de renda fixa não funcionam; a objeção segue, sem sugerir produto no lugar.

## Skills

| Skill | Quando |
| --- | --- |
| `investor-core` | sempre: persona, anti-jobs, rotas (pergunta rápida, objeção, saldo, carteira e renda fixa), suitability, regras da carteira recomendada e dos ativos foco e o download do `mercado.py` e do `conferir.py` |
| `investor-hub` | saldo em conta de um cliente e os relatórios e as prateleiras que a `investor-carteira` e a `investor-renda-fixa` leem: onde o dado está no Hub, o que se sabe do Saldo Consolidado, do Diversificação e do Positivador e a conduta com o arquivo de clientes |
| `investor-carteira` | avaliação da carteira de um cliente: fatores de risco contra a faixa da carteira recomendada do perfil, ativos fora do perfil, concentração por ativo e ativos foco para os fatores abaixo da faixa |
| `investor-renda-fixa` | título ou fundo de renda fixa para um valor de um cliente: o valor vai para os fatores de renda fixa mais abaixo do recomendado, sem passar o máximo da faixa, em ativos foco que estão na prateleira, dentro do público-alvo e do limite por ativo, com o motivo de cada linha e o resíduo explicado |

O bot instalado guarda o ponteiro. A skill completa é baixada da branch `stable` a cada uso. Os ponteiros em `ponteiros/` são gerados por `python scripts/gerar-ponteiros.py`. Não edite essa pasta à mão.

## Rotas

| Rota | Pedido | Entrega |
| --- | --- | --- |
| Pergunta rápida | um número de mercado: Selic, CDI, IPCA, taxa do Tesouro Direto, cotação | no chat, só o número, com a fonte e o horário da chamada |
| Objeção | o que o cliente disse contra uma oferta, um produto ou o mercado, ou como responder a ele | a leitura (objeção certa, em parte certa, errada ou fora do perfil), o rascunho para o cliente, as fontes e as ressalvas |
| Saldo | o saldo em conta de um cliente, pela conta | no chat, o número do Saldo Consolidado do Hub, lido por código e filtrado pela conta. Sem conta no pedido, o bot pergunta a conta |
| Carteira | avaliar a carteira de um cliente, pela conta | uma Page com o diagnóstico, sem nome, conta nem valor em R$, e no chat a conta, o link e a conclusão. Sem dizer quanto mover: aplicar um valor é a rota de renda fixa |
| Renda fixa | onde aplicar um valor de um cliente em renda fixa, pela conta | no chat, a sugestão em R$ por ativo foco, com o motivo de cada linha, os fatores de renda fixa antes e depois, o resíduo e a `carteira recomendada de MM/AAAA`. A sugestão passa pelo `conferir.py sugestao` antes de sair |
| Fora das rotas | montar carteira, produto fora da renda fixa para um valor, listar a posição | uma linha: o bot ainda não faz isso |

A rota de objeção dá o objetivo e as travas e deixa a forma com o modelo. O rascunho reconhece o que o cliente tem de razão, responde com o fato e a fonte, diz o risco verdadeiro e termina com uma pergunta sobre o cliente. Produto fora do perfil do cliente não recebe argumento de venda: o rascunho confirma a objeção e pergunta o que o cliente procura. O suitability sai da classificação de risco do produto ou, sem ela, só do caso claro (renda variável ou capital sem proteção para o perfil conservador).

## Carteira recomendada e ativos foco

A carteira recomendada e os ativos foco do escritório ficam fora deste repositório: são uma skill própria do bot, gravada e mantida pelo dono, de um mês de referência. O formato, o exemplo fictício e o validador estão em [`carteira-recomendada.md`](carteira-recomendada.md). O bot confere a skill com o `conferir.py` antes de usá-la, e a sugestão de renda fixa com o subcomando `sugestao` do mesmo script (suitability no caso claro, público-alvo, encerramento da oferta e limite por ativo). Toda sugestão cita o mês (`carteira recomendada de MM/AAAA`), e o valor que o assessor usa na conversa sai com o recomendado e a faixa ao lado, como informação. Sem a skill, com a skill recusada pelo validador ou sem o arquivo dela no Shell, a resposta da objeção diz isso nas ressalvas e não sugere produto no lugar do que o assessor trouxe, e a avaliação da carteira e a sugestão de renda fixa dizem isso numa linha e não leem a carteira.

## Script

O bot usa o `mercado.py` do Analista v2 ([`../analista-v2/README.md`](../analista-v2/README.md#script)), sem as skills dele. A `investor-core` baixa o script da `stable` (`bots/analista-v2/skills/analista-v2-mercado/scripts/`) para um arquivo temporário e só troca `/workspace/investor/mercado.py` se o arquivo baixado tiver a linha `# mercado.py`. Se o download falhar, o número não veio, e o bot não usa a cópia do disco.

Workspace deste bot: `/workspace/investor/`, só com o `mercado.py` e o `conferir.py`. Dado de cliente fica em `/tmp/investor-*` e é apagado no fim da tarefa. Page não leva nome, conta nem valor em R$ do cliente.

## Testes

`python -m pytest bots/investor/tests -q --import-mode=importlib`

O teste confere que o comando de download do `mercado.py` na `investor-core` é o da `analista-v2-mercado`, com a pasta do workspace trocada, e que o do `conferir.py` é o mesmo comando com a pasta e o nome do script trocados. Se o Analista mover o script ou mudar o comando, o teste falha. O teste do `conferir.py` roda o validador sobre o exemplo fictício, que dá `ok`, e sobre uma quebra do exemplo para cada regra. O teste do subcomando `sugestao` roda uma sugestão válida sobre o exemplo, que dá `ok` com o aviso de suitability, e uma sugestão que quebra cada trava.

## Manutenção

Criou, removeu ou renomeou skill, ou mudou a linha dela no `bot.md`? Rode `python scripts/gerar-ponteiros.py`.
