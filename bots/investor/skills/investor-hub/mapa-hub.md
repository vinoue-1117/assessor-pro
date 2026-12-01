# Mapa do Hub

Telas do Hub XP (`https://hub.xpi.com.br`) que o bot investor abre. Cada seção `## <tela>` é uma tela, e nenhuma outra seção usa `##`. Quando o Hub mudar de layout, corrija aqui.

Skill do investor cita tela pela palavra "tela" seguida do nome da seção entre crases, como em tela `Prateleira de renda fixa`. O `check.py` recusa nome citado assim que não seja uma seção deste arquivo.

Os campos estão descritos pelo texto que a tela mostra e pela posição. O que está entre aspas é o texto exato na tela.

Regras que valem em toda tela:

- O Hub é só para leitura. Clique só no que a seção da tela lista em "Controles permitidos". O que não está na lista não se clica, mesmo que pareça inofensivo.
- Nunca clique em "Comprar", "Investir", "Avise-me", "Aplicar" fora de painel de filtro, "Resgatar", "Boletar", "Confirmar", "Enviar" ou "Assinar", nem no menu "Ordens" do topo.
- Nunca clique na estrela ao lado de um item de menu ou de um cliente: ela favorita e muda a configuração do assessor.
- Tela de login aparecendo: pare e peça ao assessor que entre. Nunca digite senha, token nem código.
- Número que vai para a resposta sai de script sobre o arquivo exportado, nunca do texto lido na tela.
- Modal de filtro do Hub não fecha com Esc. Feche no "×" do canto superior direito do modal.
- O balão amarelo de chat no canto inferior direito e a aba "Fornecer feedback" na borda direita não são usados.

## Busca de cliente

- URL: não tem. É a caixa "Buscar cliente, código ou página" no alto de toda página do Hub, à esquerda da barra do topo, com a lupa na ponta direita.
- Caminho pelo menu: nenhum. A barra lateral esquerda › "Clientes" tem outra caixa, "Buscar Cliente", mas o painel dela abre com as listas "Clientes favoritados" e "Últimos visualizados", que mostram nome e conta de outros clientes antes de qualquer busca. Use a caixa do topo.
- Conferida em: 01/12/2026.

### Campos

- Ao clicar na caixa, abre embaixo dela um painel com "Encontre na busca" e dois botões, "Clientes" (marcado, fundo preto) e "Páginas". Abaixo, a lista "Clientes pesquisados recentes", com outros clientes já buscados, e no pé o botão "Limpar todos".
- Depois de digitar a conta, a lista vira "Clientes encontrados": um card com um ícone de copiar à esquerda, o nome do cliente, a linha "Código: <conta>" embaixo do nome e uma estrela à direita. Abaixo do card, a linha "Saldo disp. conta inv." com o valor à direita.
- O "Código" do card é a conta. Clicar no nome do card abre a tela `Posição consolidada` desse cliente.
- Buscar põe o cliente em "Clientes pesquisados recentes" e em "Últimos visualizados" do assessor.

### Controles permitidos

- Caixa "Buscar cliente, código ou página": clicar e digitar só a conta que o assessor pediu.
- Botão "Clientes" do painel, se estiver desmarcado.
- Nome no card de "Clientes encontrados", só quando a linha "Código:" do card é igual à conta pedida.

### Controles proibidos

- Qualquer item de "Clientes pesquisados recentes", "Clientes favoritados" ou "Últimos visualizados": é cliente que o assessor não pediu nesta conversa.
- "Limpar todos": apaga o histórico de busca do assessor.
- Estrela do card: favorita o cliente.
- Botão "Páginas".

## Posição consolidada

- URL: `https://hub.xpi.com.br/new/posicao-consolidada/#/<conta em base64>`. Entre pela tela `Busca de cliente`, não montando a URL.
- Caminho pelo menu: tela `Busca de cliente` › nome no card de "Clientes encontrados". A página abre no primeiro item do menu do topo, "POSIÇÃO CONSOLIDADA".
- Conferida em: 01/12/2026.

### Campos

- Menu do topo da página: "POSIÇÃO CONSOLIDADA", "VISÃO ATUAL DO CLIENTE", "PATRIMÔNIO", "OPEN FINANCE", "CONTA INVESTIMENTO", "TERMOS", "CARRINHO".
- Card do cliente, no alto: o nome em maiúsculas à esquerda; à direita, o selo do segmento (fundo amarelo), um ícone de presente e a seta de recolher. Abaixo, em quatro linhas de seis campos, cada um com o rótulo em negrito em cima e o valor embaixo:
  - "Cód. Cliente", "Telefone", "E-mail", "CPF", "Suitability", "Validade Cadastro";
  - "Patrimônio Curva", "Patrimônio Mercado", "Visão Patrimônio", "Saldo Disponível", "Saldo Projetado", "SOW";
  - "PL Declarado", "Tipo de Investidor", "Código Assessor", "Assessor Responsável", "Escritório", "Fee Based";
  - "Relacionamento", "CRM", "Limite do Perfil", "Limite da Política", "Risco Atual da Carteira".
- O "Cód. Cliente", primeiro campo da primeira linha, é a conta aberta. Confira que ele é igual à conta pedida antes de ler qualquer outro campo.
- Faixa azul abaixo do card: "A posição consolidada traz o detalhamento de produtos de acordo com o tipo de visualização escolhida pelo cliente - curva ou mercado".
- Quatro cards em linha: "CONTA DIGITAL", "CARTÃO XP", "SEGUROS", "CRÉDITO", cada um com um link "Ir para ..." no canto.
- Bloco de abas "CARTEIRA NACIONAL", "CARTEIRA INTERNACIONAL", "ADERÊNCIA CARTEIRA NACIONAL". Em "CARTEIRA NACIONAL": à esquerda, "Investimentos Nacionais", com os botões "Classe" e "Produto", o anel com "Patrimônio Total Nacional" e a lista de classes com o percentual; à direita, "Rentabilidade da Carteira", com o gráfico e "Rendimento", "Rentabilidade" e "Rentabilidade CDI". No pé, os links "Ir para Carrinho de Investimentos" e "Visualizar Evolução completa".
- Barra acima da lista de posições, da esquerda para a direita: "Atualizado em: <data e hora>", ícone de atualizar, "Fazer retirada", a caixa de data (abre em "Atual", com um mês por opção para trás), ícone de envelope ("Enviar relatório por e-mail"), ícone de download ("Download Pdf"), "Baixar Excel" e o botão amarelo "XPerformance".
- Lista de posições: uma linha por classe, com o anel do percentual à esquerda, o nome da classe, "Posição" e o valor à direita, e a seta de expandir na ponta. A última linha é "Saldo projetado"; a seta ao lado do valor de "Saldo Projetado" no card desce até ela.
- Classe expandida: o link "Ir para <classe>" embaixo do nome, e um bloco por subclasse, com anel e nome. Em "Fundos de investimento", as colunas de cada subclasse são "Ativo", "Data cota", "Valor cota", "Qtd. cotas", "Em cotização", "Posição", "Valor líquido" e "Aplicar/Resgatar"; nas outras classes, não conferidas. "Saldo projetado" expandida tem as colunas "Ativo" e "Posição", com as linhas "Saldo Disponível", "Garantia", "Resgate de fundo pendente", "Resgate de clube pendente", "Termos a vencer", "Utilização de conta margem", "Lançamentos futuros", "D + 1", "D + 2", "D + 3" (cada uma com a data) e "D > 3".

### Controles permitidos

- Seta de recolher do card do cliente.
- Abas "CARTEIRA NACIONAL", "CARTEIRA INTERNACIONAL" e "ADERÊNCIA CARTEIRA NACIONAL".
- Botões "Classe" e "Produto" de "Investimentos Nacionais".
- Ícone de atualizar ao lado de "Atualizado em:".
- Caixa de data, para trocar "Atual" por um mês.
- Seta de expandir na ponta de cada linha de classe e de cada ativo, e a seta ao lado do valor de "Saldo Projetado".
- "Baixar Excel": é o "Exportar" desta tela. Formato não conferido: o clique foi bloqueado na conferência.

### Controles proibidos

- "Fazer retirada".
- Ícones da coluna "Aplicar/Resgatar" (o "$" com seta para cima e para a direita, e a seta para baixo e para a esquerda com "$").
- Ícone de envelope ("Enviar relatório por e-mail").
- Ícone de download ("Download Pdf") e "XPerformance": geram documento que não é o export da tabela.
- Ícones de copiar ao lado de "Cód. Cliente", "Telefone", "E-mail" e "CPF".
- Links "Ir para ...", "Ver perfil no CRM", o ícone ao lado de "Limite da Política", "Ir para Carrinho de Investimentos", "Visualizar Evolução completa", "Ver tutorial" e o ícone de presente do card.
- Menu do topo além de "POSIÇÃO CONSOLIDADA": fora deste mapa.

## Prateleira do secundário

- URL: `https://hub.xpi.com.br/new/fundos-de-investimento#/secundario/prateleira`.
- Caminho pelo menu: barra lateral esquerda › "Investimento" › "Fundos de Investimento" (grupo FUNDOS); no menu do topo da página, "Mercado Secundário" › "Prateleira". As três abas logo abaixo do menu do topo são "Prateleira", "Posição" e "Movimentação": a prateleira é a primeira.
- Conferida em: 01/12/2026.

### Campos

- Bloco "Destaques", no alto: carrossel de cards de fundos, cada um com "Preço unitário", "Deságio", "Dividend Yield (12M)" e "Rentabilidade bruta (12M)". É um subconjunto da tabela: não usar.
- Bloco "Todos os fundos", abaixo dos destaques: abas "Cetipados", "Portfólio Renda+", "Alternativos", "Revolvência" e "Todos", nessa ordem da esquerda para a direita. Ao lado do título fica o selo "Mercado Aberto", e abaixo das abas uma frase que descreve a família.
- Linha de controles acima da tabela, da esquerda para a direita: caixa "Buscar por fundo", botão "Filtro", "Limpar"; à direita, "Colunas", "Exportar" e "Atualizar". Na aba "Todos" não há "Filtro" nem "Limpar".
- Linha de filtros abaixo, nas abas "Cetipados" e "Portfólio Renda+": "Estoque" com os botões "XP" e "Cliente", e depois "Classificação" e "Tributação". Na aba "Todos" só aparece "Estoque". Nas abas "Revolvência" e "Todos" há ainda a linha "Legenda" com o selo "Liquidez XP".
- Colunas nas abas "Cetipados" e "Portfólio Renda+": "Nome do Fundo", "Qtd. mínima", "Preço unitário", "Qtd. estoque XP", "Deságio/Ágio estoque XP", "Qtd. estoque cliente", "Deságio/Ágio estoque cliente", "Rentab. bruta (12M)", "Dividend Yield (12M)", "Risco", "Ações".
- Colunas na aba "Alternativos": "Nome do Fundo", "Qtd. mínima", "Preço unitário", "Qtd. estoque XP", "Deságio/Ágio estoque XP", "Rentab. bruta (12M)", "ROA adicional escritório", "Risco", "Ações".
- Colunas na aba "Revolvência": "Nome do Fundo", "Aplicação mínima", "Preço unitário", "Qtd. estoque XP", "Rentab. bruta", "Dividend Yield (12M)", "Risco", "Ações".
- Colunas na aba "Todos": "Nome do Fundo", "Qtd. mínima", "Preço unitário", "Qtd. disponível", "Deságio/Ágio compra", "Rentab. bruta (12M)", "Risco", "Ações". As duas fontes de estoque viram uma coluna só.
- Coluna "Ações": botão amarelo "Comprar" quando há estoque, botão branco com borda "Avise-me" quando o estoque está zerado. Os dois são proibidos.
- Seta para baixo na ponta direita de cada linha: expande o detalhe do fundo, com o nome e o tipo no alto; à esquerda, "Características", "Objetivo", "Política de gestão", "Último dividendo", "DY último dividendo", "Dividendo por cota (12M)", "Dividend yield (12M)", "Preço da cota" e "Data da cota"; à direita, o gráfico "Rentabilidade histórica" com as abas "Início", "12M", "24M" e "36M". No pé do detalhe ficam "Material para cliente", "Regulamento do fundo" e "Comprar".

### Controles permitidos

- Abas "Prateleira", "Posição" e "Movimentação" abaixo do menu do topo: só "Prateleira".
- Abas "Cetipados", "Portfólio Renda+", "Alternativos", "Revolvência" e "Todos".
- Caixa "Buscar por fundo": digitar o nome ou o código do fundo.
- Botões "XP" e "Cliente" da linha "Estoque".
- Botão "Filtro": abre o painel lateral "Filtrar listagem", com "Classificação", "Estoque disponível", "Isenção de Imposto de Renda (PF)" e "Tipo de investidor". Dentro desse painel, os botões de opção, "Limpar" e o botão amarelo "Aplicar" no rodapé do painel, que só aplica o filtro.
- Botões "Classificação" e "Tributação": abrem os modais "Filtrar por classificação" e "Filtrar por tributação". Dentro deles, os botões de opção, "Limpar", o "Aplicar" amarelo do rodapé do modal e o "×".
- "Limpar" ao lado do "Filtro".
- "Atualizar".
- "Exportar": baixa `mercado-secundario-DD-MM-AAAA.xlsx`, com a aba de planilha "Fundos" e uma linha por fundo da aba aberta da tela (export da aba "Cetipados" conferido). O cabeçalho vem com os nomes internos dos campos, não com o texto da tela: `fundName`, `minimalInitialInvestment`, `unityPrice`, `stockOfTreasuryQuotas`, `secondaryPurchaseDiscount`, `stockOfPeerToPeerQuotas`, `peerToPeerBuyDiscount`, `profitability12Gross`, `dividendYield12`, `riskGenius`. Os números vêm como texto no formato brasileiro (`1.363.203,92`), menos `profitability12Gross`, que usa ponto. O deságio vem com o sinal trocado em relação à tela: a tela mostra `-15,25%` e o arquivo traz `15,25`. O arquivo não traz CNPJ nem data da cota.
- Seta de expandir na ponta direita da linha, e as abas "Início", "12M", "24M" e "36M" do gráfico do detalhe.
- Setas do carrossel de "Destaques".

### Controles proibidos

- "Comprar" (nos cards de destaque, na coluna "Ações" e no pé do detalhe) e "Avise-me".
- "Material para cliente" (no alto do bloco "Todos os fundos" e no pé do detalhe) e "Regulamento do fundo": geram download que não é o export da tabela.
- "Colunas": abre o modal "Selecione até 10 colunas", que tem "Salvar configuração da tabela neste navegador" e "Restaurar padrão". Não mexa nas colunas.
- Abas "Posição" e "Movimentação" do alto (no menu "Mercado Secundário", "Consulte sua posição no mercado secundário" e "Acompanhe as movimentações do mercado secundário"): fora deste mapa.

## Prateleira de renda fixa

- URL: `https://hub.xpi.com.br/new/renda-fixa/#/produtos/emissao-bancaria`. Cada aba tem a própria URL: `#/produtos/destaques`, `#/produtos/emissao-bancaria`, `#/produtos/credito-privado`, `#/produtos/titulos-publicos`.
- Caminho pelo menu: barra lateral esquerda › "Investimento" › "Renda Fixa" (grupo RENDA FIXA). A página abre em "PRODUTOS", primeiro item do menu do topo, na aba "Destaques".
- Conferida em: 01/12/2026.

### Campos

- Título "Produtos". Abaixo dele, à esquerda, a caixa "Pesquisar cliente"; à direita, o botão "Segmento".
- Abas, da esquerda para a direita: "Destaques", "Emissão Bancária", "Crédito Privado", "Títulos Públicos", "Letras Fin./LIG", "Ofertas Públicas", "Tesouro Direto", "Bonds", "Treasuries", "CDs". As três últimas têm um ícone de globo.
- Linha de controles das abas de produto ("Emissão Bancária", "Crédito Privado", "Títulos Públicos"): caixa "Buscar ativo", botão "Filtro" e, conforme a aba, botões de mercado ou origem; à direita, três ícones sem texto: colunas (dois retângulos), download (seta para baixo, é o "Exportar") e recarregar (setas em círculo).
  - "Emissão Bancária": "Mercado:" com "Primário" e "Secundário".
  - "Crédito Privado": "Origem:" com "Plataforma" e "Resgate Trabalhado".
  - "Títulos Públicos": só "Filtro".
- Linha "Legenda" abaixo: selos como "Isenção de impostos", "Emissão primária", "Liquidação a termo", "Ativos exclusivos" (linha com fundo verde), "Liquidez XP", "Investidor Qualificado", "Investidor Profissional", "Incentivadas". Cada aba mostra só os seus.
- Colunas em "Emissão Bancária": "<N> Ativos" (o número de ativos da aba), "Vencimento", "Carência (em dias)", "Taxa Mín/Máx", "Gross Up: Mín/Máx", "PU", "Qtd. Disp.", "Rating", "ROA Escritório", "Risco".
- Colunas em "Crédito Privado": as mesmas, com "Duration (em anos)" entre "Vencimento" e "Carência (em dias)".
- Colunas em "Títulos Públicos": "<N> Ativos", "Vencimento", "IR", "Taxa Mín/Máx", "Gross Up: Mín/Máx", "PU", "Qtd. Disp.", "ROA Escritório", "Risco".
- Depois de "Risco", cada linha tem o ícone "$" com seta para cima e para a direita, sem texto na tela: é o botão "Investir", proibido. Na ponta direita, a seta que expande o detalhe: "Instrumento", "PU da emissão", "Código CETIP", "Amortização", "Juros", "Data da Emissão", "Duration (em anos)", "Data de Vencimento", "Volume da emissão".
- Aba "Destaques": bloco "Melhores taxas por vencimento", com "Filtros", "Indexador:" ("Pré-Fixado", "IPC-A", "% CDI", "CDI+") e colunas "Ativo", "Vencimento até", "Taxa Mín/Máx", "Gross Down: Mín/Máx", "P.U.", "Qtd. Disp.", "ROA Escritório". Embaixo, "Tamanho da Página" e as setas de página.

### Controles permitidos

- Abas "Destaques", "Emissão Bancária", "Crédito Privado" e "Títulos Públicos".
- Caixa "Buscar ativo": digitar o nome do emissor ou do título.
- Botões "Primário" e "Secundário" (em "Emissão Bancária"), "Plataforma" e "Resgate Trabalhado" (em "Crédito Privado"), e os botões de "Indexador:" (em "Destaques").
- Botão "Filtro": abre o modal "Filtrar lista". As seções mudam com a aba; em "Emissão Bancária" são "Categorias", "Tipo de mercado", "Indexador", "Aplicação mínima (R$)", "Carência", "Vencimento", "Imposto de renda", "Investidor" e "Rating". Dentro dele, os botões de opção, o campo de data de "Vencimento", "Limpar", "VER RESULTADOS" e o "×".
- Ícone de download à direita da linha de controles: é o "Exportar". Baixa `produtos-renda-fixa-<aba>.xlsx` (em "Emissão Bancária", `produtos-renda-fixa-emissao-bancaria.xlsx`), com a aba de planilha "Resultado" e uma linha por ativo da aba aberta: o total de linhas bate com o "<N> Ativos" da tela. Cabeçalho: "Ativo", "Ticker", "Instrumento", "Indexador", "Juros", "Primeira Data de Juros", "Amortização", "Primeira Data de Amortização", "Isento", "Rating", "Risco", "Vencimento", "Tax.Mín", "Tax.Máx", uma coluna "Tax.Máx - <segmento>" para "Digital", "Exclusive", "Signature", "Unique" e "Private", "ROA E. Aprox.", "GrossUp Tax.Mín", "GrossUp Tax.Máx", as mesmas cinco "GrossUp Tax.Máx - <segmento>", "Taxa de Emissão", "Data de Emissão", "Público", "GrossDown Tax.Mín", "GrossDown Tax.Máx", "Carência", "Qtd Mín.". As taxas vêm como texto (`IPC-A + 7,27%`) e o "Vencimento" vem como data. O arquivo não traz "PU" nem "Qtd. Disp.": esses dois só existem na tela. Conferido em "Emissão Bancária"; nas outras abas, não.
- Ícone de recarregar à direita da linha de controles.
- Seta de expandir na ponta direita da linha.
- "Tamanho da Página" e setas de página, em "Destaques".

### Controles proibidos

- Ícone "$" com seta em cada linha ("Investir").
- "Criar compra trabalhada", que a página guarda escondido junto dos botões de mercado e pode aparecer conforme o filtro.
- Caixa "Pesquisar cliente": põe um cliente na tela. Cliente só se abre pela tela "Busca de cliente", depois da trava de conta.
- Botão "Segmento" e ícone de colunas: mudam a configuração da tela.
- Menu do topo além de "PRODUTOS" ("FERRAMENTAS", "POSIÇÕES", "ACOMPANHAMENTO", "MERCADO", "SWAP", "COE", "COMPROMISSADAS", "CENTRAL DE CRÉDITO PRIVADO"): fora deste mapa.
- Abas "Letras Fin./LIG", "Ofertas Públicas", "Tesouro Direto", "Bonds", "Treasuries" e "CDs": não conferidas.
