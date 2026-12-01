# Bots

Cada bot do Grok Bot mantido neste repositório tem uma pasta aqui. Os computadores dos bots leem a branch `stable`. A `main` só chega neles quando o dono do repositório promove.

## Pasta de um bot

Bot é toda pasta que tem `bot.md`. Bots do mesmo produto ficam juntos (`assessor/envio`, `assessor/zap`); bot sozinho fica direto em `bots/<bot>/`.

| Caminho | Conteúdo |
| --- | --- |
| `bot.md` | A ficha do bot: perfil, skills, rotinas e conexões. É o que o [`instalar.md`](instalar.md) lê |
| `skills/<skill>/SKILL.md` | A skill completa. Script que só ela usa fica em `skills/<skill>/scripts/` |
| `ponteiros/<skill>/SKILL.md` | Gerado por `python scripts/gerar-ponteiros.py`. Não editar à mão |
| `README.md` | O prompt de instalação, na seção `## Instalar`. Para quem mantém o bot, o que as skills e os scripts fazem |
| `tests/` | Testes em pytest, na pasta do bot ou na do produto. Um arquivo de teste não importa outro: o `check` roda o pytest com `--import-mode=importlib` |

O que mais for só do bot fica na pasta dele: template de página, script de apoio, exemplo de saída.

## bot.md

O título é o nome do bot no repositório. Na instalação ele não é comparado com o nome que o bot tem no chat. As quatro seções existem sempre, com `Nenhuma.` quando não houver o que listar.

- `## Perfil`: o texto do perfil do bot, copiado sem alteração na instalação. Mantenha curto e mande seguir a skill `<bot>-core`: a persona e as regras ficam nela, e assim chegam ao bot por download, sem reinstalar.
- `## Skills`: uma linha por skill, no formato ``- `nome-da-skill`: quando usar``. A frase vira a description do ponteiro. A lista tem que bater com as pastas de `skills/`; o gerador para se sobrar ou faltar.
- `## Rotinas`: cada rotina com horário e o que ela executa.
- `## Conexões`: o que o dono precisa conectar.

O nome de cada skill é único no repositório: no plano particular, os ponteiros de todos os bots do dono ficam na mesma biblioteca. Comece pelo nome do bot ou do produto (`assessor-zap-enviar`).

## Ponteiro

O bot instalado não guarda a skill completa. Ele guarda o ponteiro, que baixa a skill completa da `stable` a cada uso. Por isso uma correção promovida chega a todos os bots sem reinstalar. O que fica gravado é o perfil do bot e a lista de ponteiros: mudar um dos dois pede colar de novo o prompt de instalação no chat do bot. O bot segue o [`instalar.md`](instalar.md) e se ajusta.

Onde o ponteiro fica depende do plano. Bot de time guarda os ponteiros nas skills próprias, que só ele vê. Bot do plano particular não guarda skill própria: os ponteiros vão para a biblioteca de skills do dono, e todo bot vê os ponteiros de todos. O bot reconhece os seus pela pasta na URL (`bots/<caminho>/skills/`). O funcionamento da plataforma está em [`docs/grokbot.md`](../docs/grokbot.md).

## Prompt de instalação

Fica no `README.md` da pasta do bot, na seção `## Instalar`, e em nenhum outro arquivo. O dono cola no chat do bot para instalar, atualizar e conferir se o bot está funcionando. Bot de time só se instala por ele, porque o bot construtor não acessa as skills próprias do bot. Bot pessoal também pode ser instalado pelo bot construtor, sem este prompt. O prompt diz a função do bot: o nome pode ser outro. Formato:

```
Atualize suas skills pelo Assessor Pro, caminho <caminho>, seguindo https://raw.githubusercontent.com/vinoue-1117/assessor-pro/stable/bots/instalar.md.
Antes de começar, confira que você é o bot que <função> (seu nome pode ser outro). Se você for <outro bot> ou outro bot qualquer, pare e diga que este prompt é para outro bot.
Não apague nem altere planilha, histórico de envios ou contatos do workspace.
No fim, mostre a checklist do instalar.md marcada.
```

`<caminho>` é a pasta do bot dentro de `bots/`. O gerador para se o bloco `## Instalar` não tiver `caminho <caminho>,` e a URL do `instalar.md`.

## O que não entra

O repositório é público e o histórico não se apaga.

- Nenhum bot deste repo precisa de chave de API ou token.
- Dado de cliente: nome, conta, telefone, e-mail, valor, posição de carteira. PDF, planilha, CSV e zip não são versionados, e o `check` recusa esses formatos.
- Nome, telefone ou e-mail de terceiro.
- Amostra para teste usa valor fictício em tudo que é do cliente. De real, só o layout das linhas e o que é igual para todos.

## Antes de abrir PR

`python scripts/check.py`

O mesmo comando roda em toda PR. Ele recusa arquivo de dado versionado, recusa tela do Hub citada numa skill do investor (tela `<nome>`) que não seja seção do mapa `bots/investor/skills/investor-hub/mapa-hub.md`, confere os ponteiros contra as skills e roda os testes. A recusa de arquivo de dado roda também num segundo workflow (`dados.yml`), com o `check.py` da branch de destino sobre a lista de arquivos da PR: mexer no `check.py` na mesma PR não a desliga. Ele não lê o texto dos arquivos atrás de dado de cliente: essa conferência é de quem abre e de quem revisa a PR.

Uma PR mexe em um bot: a pasta dele em `bots/` e a pasta dele em `evals/`. Mudança em `scripts/` ou neste arquivo vai em PR separada.

## Publicar

A edição entra na `main` por PR. Quem promove é o dono do repositório:

`git push origin main:stable`

A promoção nunca vai por PR, e agente não abre PR para a `stable`. O repositório só aceita squash, e o squash criaria na `stable` um commit que a `main` não tem. O push seguinte deixaria de ser fast-forward e seria recusado, porque a `stable` não aceita force push.
