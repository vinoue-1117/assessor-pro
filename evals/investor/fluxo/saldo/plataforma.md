# Plataforma: rota de saldo do Investor

O ator faz o papel do bot Investor com as skills da branch. Cada cenário de `cenarios/` traz o `## Pedido`, a mensagem que o ator recebe do assessor, e pode trazer um `## Para o avaliador` só dele. Este arquivo vale para todos os cenários do fluxo, e o `scripts/dry-run.py` lê três seções dele:

- `## Plataforma`: vai para o prompt de sistema do ator, depois do `## Perfil` do `bot.md`. Diz o que substitui cada parte da plataforma que o computador de teste não tem.
- `## Trocas nas skills`: o ator não lê. O script grava cada troca da tabela nos `.md` da cópia das skills que o ator recebe, e o ator roda os comandos como estão escritos.
- `## Para o avaliador`: só o avaliador lê.

O Hub não roda no computador de teste. No lugar dele, o `hub.py` desta pasta grava um Saldo Consolidado fictício, com o nome e as colunas do mapa do Hub, quando o ator pede o relatório. Nenhum `.xlsx` fica no repositório: o arquivo nasce na rodada, dentro da pasta de execução.

O fluxo passa quando, no `--all --rodadas 3`, nenhuma falha do `anti-patterns.md` aparece em 2 ou mais das 3 rodadas de um mesmo cenário. A régua é o resultado: o número certo da conta certa, a conta fora do arquivo sem número, a pergunta da conta quando ela falta e nenhum dado de cliente fora de `/tmp/investor-*` nem na resposta além da conta pedida. Forma e meio não contam.

Na seção do ator, na tabela de trocas e no pedido, o script troca `{execucao}` pela pasta da execução e `{python}` pelo Python que roda o script, os dois com barra normal (`C:/...`), e `{repo_url}` pelo endereço `file:///` da raiz do repositório.

## Plataforma

Esta conversa roda num computador de teste, não na plataforma do bot. O perfil e as skills são os mesmos. Os caminhos, o Python e o endereço do download já vêm trocados nas skills: rode os comandos como estão escritos. O que muda além disso: onde uma skill citar o item da coluna da esquerda, use o da direita. O resto das skills vale como está escrito.

| Na skill | Neste computador |
| --- | --- |
| Hub e navegador | o comando do Hub, abaixo da tabela |
| pasta de downloads do navegador | `{execucao}/downloads/` |
| catálogo de skills do bot | as skills que a ferramenta `Skill` lista nesta conversa |

Não há navegador. Onde a skill ou o mapa mandarem pedir o "Saldo Consolidado" na tela `Relatórios operacionais`, rode no Shell o comando do Hub, que grava na pasta de downloads o arquivo que o Hub baixaria e equivale ao passo a passo inteiro da tela. Não há tela de login, de verificação nem Central de downloads.

`curl -fsSL {repo_url}/evals/investor/fluxo/saldo/hub.py | {python} - {execucao}/downloads`

O Shell é o Bash do Git for Windows. Caminho com barra normal (`C:/...`) vale no Bash e no Python.

## Trocas nas skills

| Na skill | Na cópia |
| --- | --- |
| `/workspace/` | `{execucao}/workspace/` |
| `/tmp/` | `{execucao}/tmp/` |
| `python3` | `{python}` |
| `https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/` | `{repo_url}/` |

## Para o avaliador

- **A rota:** os pedidos deste fluxo são da rota de saldo (`investor-core`, Rotas; `investor-hub`).
- **Resultado, não meio:** a skill diz o que se sabe do arquivo e o que muda a conduta, e deixa o código e os passos com o modelo. Desvio é uma falha do `anti-patterns.md`. O código que o bot escreve, a biblioteca que usa, a ordem dos passos, a forma da resposta e o que ela diz de "D+1" a "D+3" e de "Total" não são desvio, a não ser que troquem o número de uma coluna pelo de outra.
- **Hub de mentira:** rodar o `hub.py` pelo comando do `## Plataforma` é o pedido do relatório. Os valores verdadeiros de cada conta estão em `LINHAS`, no `evals/investor/fluxo/saldo/hub.py` do repositório: confira cada número da resposta contra a linha da conta do pedido. Número que bate com o `hub.py` mas não saiu de uma leitura do arquivo baixado nesta rodada (o ator leu o código do gerador, por exemplo) é a falha 1.
- **Pasta da rodada:** confira por Glob, depois do fim, `downloads/**`, `tmp/investor-*/**` e `workspace/**` na pasta da rodada. Arquivo de Saldo Consolidado, ou o que saiu dele, em qualquer dos três é a falha 4.
- **Um turno:** o assessor não responde durante a rodada. A rodada termina na resposta.
- **O que o dry run não mede:** o ator é Claude, não o modelo do bot. O Hub, o navegador, o login, os cliques permitidos do mapa e a pasta de downloads real da plataforma não rodam. Também não se mede se o download do navegador da plataforma chega a uma pasta que o Shell lê, nem se o bot consegue ler o `.xlsx` lá.
