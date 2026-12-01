# Mapa do Hub

Telas do Hub XP (`https://hub.xpi.com.br`) que o bot investor abre. Cada seção `## <tela>` é uma tela, e nenhuma outra seção usa `##`. Skill do investor cita tela pela palavra "tela" seguida do nome da seção entre crases, como em tela `Prateleira de renda fixa`; o `check.py` recusa nome citado assim que não seja seção deste arquivo. Quando o Hub mudar de layout, corrija aqui.

Em toda tela:

- Clique só no que a tela lista em "Permitido". O resto não se clica, mesmo que pareça inofensivo. "Proibido" nomeia só o que se confunde com controle permitido ou não tem texto na tela.
- Nunca clique em "Comprar", "Investir", "Aplicar", "Resgatar", "Avise-me", "Boletar", "Confirmar", "Enviar", "Assinar", no menu "Ordens" do topo nem em estrela (ela favorita).
- Número sai de script sobre o arquivo exportado, nunca do texto da tela.
- Tela de login: pare e peça ao assessor que entre. Nunca digite senha, token nem código.

## Busca de cliente

- Onde: caixa "Buscar cliente, código ou página", no alto de toda página do Hub, à esquerda.
- Conferida em: 01/12/2026.
- Trava: digite só a conta pedida. O resultado aparece embaixo da caixa, em "Clientes encontrados", num card com o nome e a linha "Código: <conta>". Clique no nome só se o "Código" for igual à conta pedida. O clique abre a tela `Posição consolidada`.

Permitido: a caixa; o nome no card com o "Código" certo.

Proibido:

- A lista "Clientes pesquisados recentes", que abre ao clicar na caixa, antes de digitar: são outros clientes.
- "Limpar todos", no pé dessa lista.
- A caixa "Buscar Cliente" do menu lateral "Clientes": o painel dela abre listando outros clientes.

## Posição consolidada

- URL: `https://hub.xpi.com.br/new/posicao-consolidada/#/<conta em base64>`. Entre pela tela `Busca de cliente`, não pela URL.
- Conferida em: 01/12/2026.
- Trava: no card do alto, o primeiro campo, "Cód. Cliente", é a conta aberta. Confira que é a conta pedida antes de ler qualquer coisa. O perfil do cliente é o campo "Suitability", na mesma linha.
- Export: "Baixar Excel", na barra acima da lista de posições (a barra que começa com "Atualizado em:"). Formato do arquivo não conferido.

Permitido: "Baixar Excel"; o ícone de atualizar ao lado de "Atualizado em:".

Proibido:

- "Fazer retirada", na mesma barra do "Baixar Excel".
- Na mesma barra, o ícone de envelope (envia relatório por e-mail), o ícone de download sem texto (PDF) e "XPerformance".
- Os ícones "$" com setas na coluna "Aplicar/Resgatar" das posições.

## Prateleira do secundário

- URL: `https://hub.xpi.com.br/new/fundos-de-investimento#/secundario/prateleira`. Pelo menu: barra lateral › "Investimento" › "Fundos de Investimento", e no topo da página "Mercado Secundário" › "Prateleira".
- Conferida em: 01/12/2026.
- Export: no bloco "Todos os fundos", escolha a aba da família ("Cetipados", "Portfólio Renda+", "Alternativos", "Revolvência" ou "Todos") e clique em "Exportar", à direita da linha da caixa "Buscar por fundo". O arquivo traz só a aba aberta.

Permitido: as cinco abas da família; "Exportar"; "Atualizar".

Proibido:

- "Material para cliente", no alto do bloco: também baixa arquivo, mas não é a tabela.
- "Colunas", entre a busca e o "Exportar": muda a tabela que o export traz.

## Prateleira de renda fixa

- URL: `https://hub.xpi.com.br/new/renda-fixa/#/produtos/<aba>`, com `emissao-bancaria`, `credito-privado` ou `titulos-publicos` no lugar de `<aba>`. Pelo menu: barra lateral › "Investimento" › "Renda Fixa".
- Conferida em: 01/12/2026. Export conferido em "Emissão Bancária". Abas "Letras Fin./LIG", "Ofertas Públicas", "Tesouro Direto", "Bonds", "Treasuries" e "CDs" não conferidas.
- Export: escolha a aba e clique no ícone de download (seta para baixo, sem texto), o do meio dos três ícones à direita da caixa "Buscar ativo". O arquivo traz só a aba aberta e não tem "PU" nem "Qtd. Disp.".

Permitido: as abas "Emissão Bancária", "Crédito Privado" e "Títulos Públicos"; o ícone de download; o ícone de recarregar (setas em círculo), o último dos três.

Proibido:

- O ícone "$" com seta em cada linha da tabela: é o "Investir".
- A caixa "Pesquisar cliente", abaixo do título "Produtos": cliente só se abre pela tela `Busca de cliente`.
- O primeiro dos três ícones (dois retângulos): muda as colunas.
