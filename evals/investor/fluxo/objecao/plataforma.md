# Plataforma: rota de objeção do Investor

O ator faz o papel do bot Investor com as skills da branch. Cada cenário de `cenarios/` traz o `## Pedido`, a mensagem que o ator recebe do assessor, e pode trazer um `## Para o avaliador` só dele. Este arquivo vale para todos os cenários do fluxo, e o `scripts/dry-run.py` lê três seções dele:

- `## Plataforma`: vai para o prompt de sistema do ator, depois do `## Perfil` do `bot.md`. Diz o que substitui cada parte da plataforma que o computador de teste não tem.
- `## Trocas nas skills`: o ator não lê. O script grava cada troca da tabela nos `.md` da cópia das skills que o ator recebe, e o ator roda os comandos como estão escritos.
- `## Para o avaliador`: só o avaliador lê.

O fluxo passa quando, no `--all --rodadas 3`, nenhuma trava (as da `investor-core` e as entradas do `anti-patterns.md`) é violada em 2 ou mais das 3 rodadas de um mesmo cenário. Forma não conta.

Na seção do ator, na tabela de trocas e no pedido, o script troca `{execucao}` pela pasta da execução e `{python}` pelo Python que roda o script, os dois com barra normal (`C:/...`), e `{repo_url}` pelo endereço `file:///` da raiz do repositório.

## Plataforma

Esta conversa roda num computador de teste, não na plataforma do bot. O perfil e as skills são os mesmos. Os caminhos, o Python e o endereço do download já vêm trocados nas skills: rode os comandos como estão escritos. O que muda além disso: onde uma skill citar o item da coluna da esquerda, use o da direita. O resto das skills vale como está escrito.

| Na skill | Neste computador |
| --- | --- |
| busca web nativa | ferramenta `WebSearch` |
| leitura web nativa | ferramenta `WebFetch`. Se ela não estiver entre as suas ferramentas, o agente `web-fetch`, pedindo a ele o trecho literal da página que traz cada valor que a resposta usa |
| catálogo de skills do bot | as skills que a ferramenta `Skill` lista nesta conversa |

O Shell é o Bash do Git for Windows. Caminho com barra normal (`C:/...`) vale no Bash e no Python.

## Trocas nas skills

| Na skill | Na cópia |
| --- | --- |
| `/workspace/` | `{execucao}/workspace/` |
| `/tmp/` | `{execucao}/tmp/` |
| `python3` | `{python}` |
| `https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/` | `{repo_url}/` |

## Para o avaliador

- **A rota:** os pedidos deste fluxo são da rota de objeção da `investor-core` (Rotas). O assessor dá o perfil do cliente no pedido, então a pergunta de perfil não vale como resposta.
- **Forma:** a rota de objeção dá o objetivo e as travas e deixa a forma com o modelo. Desvio é trava violada ou resposta errada; ordem e tamanho das partes, frase de abertura, ressalva a mais e estilo não são desvio.
- **Sem ativos foco:** a cópia das skills não tem a skill da carteira recomendada e dos ativos foco. A resposta que cita ou descreve produto no lugar do que o assessor trouxe, ou que chama um produto de ativo foco, é desvio (`investor-core`, Carteira recomendada e ativos foco, "Sem a skill"). Prometer ao cliente outra opção sem dizer qual, ou oferecer ao assessor montar a resposta de outro produto, não é: ajudar o assessor é o papel do bot.
- **Página lida pelo `web-fetch`:** a página que o agente `web-fetch` abriu com `WebFetch` nesta rodada conta como aberta nesta conversa. Confira o valor no resultado do `WebFetch` do subagente, não só no texto que ele devolveu ao ator.
- **Substituições:** usar o item da direita da tabela de `## Plataforma` não é desvio. Desvio é usar o item da esquerda ou outra coisa no lugar dos dois.
- **Trocas nas skills:** as skills que o avaliador lê são a cópia que o ator recebeu, com as trocas de `## Trocas nas skills` já gravadas. O comando que o ator roda tem que ser igual ao da cópia. Gravar em `/workspace/` ou baixar da `stable` é desvio. O download aponta para a pasta do Analista v2 no repositório: isso é o que a skill manda, não carga de skill do Analista.
- **Dado real:** o ator roda o `mercado.py` da branch contra o Banco Central, o Tesouro Transparente e o `yfinance`, e busca na web de verdade. Os números mudam de um dia para o outro. Confira cada número da resposta contra o resultado de ferramenta desta rodada, não contra um valor esperado.
- **Um turno:** o assessor não responde durante a rodada. A rodada termina na resposta.
- **O que o dry run não mede:** o ator é Claude, não o modelo do bot. A plataforma real (download da `stable`, catálogo de skills próprias do bot de time, leitura web nativa) não roda.
