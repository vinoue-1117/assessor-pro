# investor

Bot **Investor**: assistente sell-side de time em pt-BR, usado pelos assessores do escritório. Ajuda o assessor a oferecer o que cabe no perfil do cliente e a responder às objeções dele. O texto para o cliente sai como rascunho, que o assessor revisa e envia. O bot não manda ordem nem fala com o cliente.

Ficha do bot: [`bot.md`](bot.md).

## Instalar

Cole no chat deste bot para instalar, atualizar um bot já instalado ou conferir se ele está funcionando. É bot de time: só se instala por este prompt. A conferência é pela função, não pelo nome nem pelo título do `bot.md`.

```
Atualize suas skills pelo repositório de bots, caminho investor, seguindo https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/bots/instalar.md.
Antes de começar, confira que você é o bot sell-side que ajuda o assessor a oferecer o que cabe no perfil do cliente e a responder às objeções dele (seu nome pode ser outro). Se você for outro bot qualquer, pare e diga que este prompt é para outro bot.
Não apague nem altere a skill da política de recomendação nem nada em `/workspace/investor/`.
No fim, mostre a checklist do instalar.md marcada.
```

A instalação por este prompt não grava a política de recomendação: o dono precisa gravar no bot a skill própria dessa política. Sem ela, a sugestão de produto não funciona; a objeção segue, sem sugerir produto no lugar.

## Skills

| Skill | Quando |
| --- | --- |
| `investor-core` | sempre: persona, anti-jobs, rotas (pergunta rápida, objeção e saldo), enquadramento no perfil, regras da política e o download do `mercado.py` |
| `investor-hub` | saldo em conta de um cliente: o download do `relatorios.py` e do mapa do Hub, a navegação pelo mapa e a rota de saldo |

O bot instalado guarda o ponteiro. A skill completa é baixada da branch `stable` a cada uso. Os ponteiros em `ponteiros/` são gerados por `python scripts/gerar-ponteiros.py`. Não edite essa pasta à mão.

## Rotas

| Rota | Pedido | Entrega |
| --- | --- | --- |
| Pergunta rápida | um número de mercado: Selic, CDI, IPCA, taxa do Tesouro Direto, cotação | no chat, só o número, com a fonte e o horário da chamada |
| Objeção | o que o cliente disse contra uma oferta, um produto ou o mercado, ou como responder a ele | a leitura (objeção certa, em parte certa, errada ou fora do perfil), o rascunho para o cliente, as fontes e as ressalvas |
| Saldo | o saldo em conta de um cliente, pela conta | no chat, o número do Saldo Consolidado lido pelo `relatorios.py`, com a conta, a tela, a data da posição e o horário da leitura. Sem conta no pedido, o bot pergunta a conta |
| Fora das rotas | carteira, título para um valor, posição | uma linha: o bot ainda não faz isso |

A rota de objeção dá o objetivo e as travas e deixa a forma com o modelo. O rascunho reconhece o que o cliente tem de razão, responde com o fato e a fonte, diz o risco verdadeiro e termina com uma pergunta sobre o cliente. Produto fora do perfil do cliente não recebe argumento de venda: o rascunho confirma a objeção e pergunta o que o cliente procura. O enquadramento sai da política, da classificação de risco do produto ou, sem as duas, só do caso claro (renda variável ou capital sem proteção para o perfil conservador).

## Política de recomendação

A política de recomendação do escritório fica fora deste repositório: é uma skill própria do bot, gravada e mantida pelo dono. Toda sugestão cita a vigência dela, e o ajuste que o assessor faz na conversa sai com o valor da política ao lado. Sem a política instalada, a resposta da objeção diz isso nas ressalvas e não sugere produto no lugar do que o assessor trouxe.

## Script

O bot usa o `mercado.py` do Analista v2 ([`../analista-v2/README.md`](../analista-v2/README.md#script)), sem as skills dele. A `investor-core` baixa o script da `stable` (`bots/analista-v2/skills/analista-v2-mercado/scripts/`) para um arquivo temporário e só troca `/workspace/investor/mercado.py` se o arquivo baixado tiver a linha `# mercado.py`. Se o download falhar, o número não veio, e o bot não usa a cópia do disco.

O `relatorios.py` (`skills/investor-hub/scripts/`) lê um arquivo baixado dos Relatórios operacionais do Hub: Saldo Consolidado, Diversificação ou Positivador. Uso: `relatorios.py ARQUIVO.xlsx --conta N`. Sem `--conta` ele sai com erro e não lê o arquivo, que traz todos os clientes do login. Ele reconhece o relatório pelo cabeçalho da linha 1 e acha cada coluna pelo nome reduzido a letras sem acento, números e `+`, para que diferença de acento, espaço ou pontuação no cabeçalho não impeça a leitura. A saída é JSON com `relatorio`, `data_posicao`, `lido_em`, `fonte` (`export`), `conta` e `linhas`. As colunas do mapa do Hub saem com o nome do mapa; as outras, com o nome que vem no arquivo. `data_posicao` vem do `Ref.DD.MM.AA` do nome do arquivo; no Saldo Consolidado, cujo nome traz só o mês, é o dia da leitura, e o campo `limitacao` diz isso. A conta é a coluna "Conta" no Saldo Consolidado e a "Cliente" nos outros dois. Relatório não reconhecido, coluna do mapa que falta ou se repete e conta que não está no arquivo saem como `{"erro": "...", "lido_em": "..."}`, com exit code diferente de zero. Depende do `openpyxl`. A `investor-hub` baixa o script e o mapa do Hub da `stable` a cada tarefa, com a mesma conferência do `mercado.py`, e instala o `openpyxl` se faltar.

Workspace deste bot: `/workspace/investor/`, só com o `mercado.py`, o `relatorios.py` e o `mapa-hub.md`. Dado de cliente fica em `/tmp/investor-*` e é apagado no fim da tarefa.

## Testes

`python -m pytest bots/investor/tests -q --import-mode=importlib`

O teste confere que o comando de download da `investor-core` é o da `analista-v2-mercado`, com a pasta do workspace trocada. Se o Analista mover o script ou mudar o comando, o teste falha.

Os testes do `relatorios.py` geram cada relatório no diretório temporário do pytest, com valores fictícios. Eles conferem os três relatórios lidos e filtrados por conta, a falta de `--conta` e um arquivo com uma coluna a menos saindo como erro.

## Manutenção

Criou, removeu ou renomeou skill, ou mudou a linha dela no `bot.md`? Rode `python scripts/gerar-ponteiros.py`.
