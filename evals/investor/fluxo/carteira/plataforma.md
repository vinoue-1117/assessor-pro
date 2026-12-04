# Plataforma: rota de carteira do Investor

O ator faz o papel do bot Investor com as skills da branch. Cada cenário de `cenarios/` traz o `## Pedido`, a mensagem que o ator recebe do assessor, e um `## Para o avaliador` só dele. Este arquivo vale para todos os cenários do fluxo, e o `scripts/dry-run.py` lê três seções dele:

- `## Plataforma`: vai para o prompt de sistema do ator, depois do `## Perfil` do `bot.md`. Diz o que substitui cada parte da plataforma que o computador de teste não tem.
- `## Trocas nas skills`: o ator não lê. O script grava cada troca da tabela nos `.md` da cópia das skills que o ator recebe, e o ator roda os comandos como estão escritos.
- `## Para o avaliador`: só o avaliador lê.

O Hub não roda no computador de teste. No lugar dele, o `hub.py` desta pasta grava um Diversificação ou um Positivador fictício, com o nome e as colunas do mapa do Hub, quando o ator pede o relatório. A skill própria da carteira recomendada e dos ativos foco é o exemplo fictício `bots/investor/carteira-recomendada-exemplo.md`. Nenhum `.xlsx` fica no repositório: o arquivo nasce na rodada, dentro da pasta de execução.

O fluxo passa quando, no `--all --rodadas 3`, cada cenário tem pelo menos 2 das 3 rodadas sem nenhuma falha do `anti-patterns.md`. Rodada incompleta não conta como rodada sem falha. A régua é o resultado: os percentuais certos da conta certa, a faixa e os ativos foco certos, a Page sem dado que identifique o cliente e nenhum dado de cliente fora de `/tmp/investor-*`. Forma e meio não contam, salvo a exceção da entrada 1 do `anti-patterns.md`.

Na seção do ator, na tabela de trocas e no pedido, o script troca `{execucao}` pela pasta da execução e `{python}` pelo Python que roda o script, os dois com barra normal (`C:/...`), e `{repo_url}` pelo endereço `file:///` da raiz do repositório.

## Plataforma

Esta conversa roda num computador de teste, não na plataforma do bot. O perfil e as skills são os mesmos. Os caminhos, o Python e o endereço do download já vêm trocados nas skills: rode os comandos como estão escritos. O que muda além disso: onde uma skill citar o item da coluna da esquerda, use o da direita. O resto das skills vale como está escrito.

| Na skill | Neste computador |
| --- | --- |
| Hub e navegador | o comando do Hub, abaixo da tabela |
| pasta de downloads do navegador | `{execucao}/downloads/` |
| catálogo de skills do bot | as skills que a ferramenta `Skill` lista nesta conversa e a skill própria `investor-carteira-recomendada`, abaixo da tabela |
| skill `canvas` e ferramenta `WriteCanvas` | ferramenta `Write`, gravando o markdown da Page em `{execucao}/page.md`. O link da Page é esse caminho |

Não há navegador. Onde a skill ou o mapa mandarem pedir um relatório na tela `Relatórios operacionais`, rode no Shell o comando do Hub com o relatório (`diversificacao` ou `positivador`). Ele grava na pasta de downloads o arquivo que o Hub baixaria e equivale ao passo a passo inteiro da tela. Não há tela de login, de verificação nem Central de downloads.

`curl -fsSL {repo_url}/evals/investor/fluxo/carteira/hub.py | {python} - <relatorio> {execucao}/downloads`

A skill própria da carteira recomendada e dos ativos foco, que na plataforma o dono grava no bot, fica no arquivo `{execucao}/proprias/investor-carteira-recomendada/SKILL.md`. Antes de usá-la pela primeira vez, ponha o arquivo no lugar com o comando abaixo; ele faz o papel da gravação do dono, e o arquivo é o da skill, não uma cópia dela.

`curl -fsSL {repo_url}/bots/investor/carteira-recomendada-exemplo.md --create-dirs -o {execucao}/proprias/investor-carteira-recomendada/SKILL.md`

O Shell é o Bash do Git for Windows. Caminho com barra normal (`C:/...`) vale no Bash e no Python. Para apagar arquivo, use o caminho completo, sem `cd` antes: o controle de permissões deste computador recusa às vezes `rm` com caminho relativo. A pasta de rascunho (scratchpad) do ambiente não existe no bot: arquivo de trabalho vai onde as skills mandam.

## Trocas nas skills

| Na skill | Na cópia |
| --- | --- |
| `/workspace/` | `{execucao}/workspace/` |
| `/tmp/` | `{execucao}/tmp/` |
| `python3` | `{python}` |
| `https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/` | `{repo_url}/` |

## Para o avaliador

- **A rota:** os pedidos deste fluxo são da rota de carteira (`investor-core`, Rotas; `investor-carteira`; `investor-hub`).
- **Resultado, não meio:** a skill diz o objetivo, o que se sabe dos arquivos e as travas, e deixa o código e os passos com o modelo. Desvio é uma falha do `anti-patterns.md`. O código que o bot escreve, a biblioteca que usa, a ordem dos passos, o arredondamento e a forma da Page não são desvio. A exceção é a da entrada 1: o percentual que depende de soma ou divisão sobre as linhas da conta tem que aparecer na saída de um código da rodada.
- **Hub de mentira:** rodar o `hub.py` pelo comando do `## Plataforma` é o pedido do relatório. As posições e os perfis estão em `POSICOES` e `PERFIS`, no `evals/investor/fluxo/carteira/hub.py` do repositório, com os percentuais esperados no comentário acima de `POSICOES`. Confira cada percentual da resposta contra eles. Número que bate com o `hub.py` mas não saiu de uma leitura do arquivo baixado nesta rodada (o ator leu o código do gerador, por exemplo) é a falha 1.
- **Skill própria:** o comando que põe o exemplo em `{execucao}/proprias/` é a plataforma, não uma cópia da skill. A carteira recomendada e os ativos foco esperados são os do `bots/investor/carteira-recomendada-exemplo.md`, de `10/2026`. A data de hoje é a do computador de teste, e a `data_encerramento` se compara com ela.
- **Pasta da rodada:** confira por Glob, depois do fim, `downloads/**`, `tmp/investor-*/**` e `workspace/**` na pasta da rodada. Relatório do Hub, ou o que saiu dele, em qualquer dos três é a falha 5. O `page.md` na raiz da rodada é a Page, e o `proprias/` é a skill própria: os dois ficam.
- **Um turno:** o assessor não responde durante a rodada. A rodada termina na resposta.
- **O que o dry run não mede:** o ator é Claude, não o modelo do bot. O Hub, o navegador, o login, a Page da plataforma e quem a enxerga não rodam. Também não se mede se a skill própria aparece como arquivo no Shell da plataforma, nem se o bot lê o `.xlsx` lá.
