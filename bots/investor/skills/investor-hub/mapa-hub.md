# Mapa do Hub

O Hub XP (`https://hub.xpi.com.br`) é o sistema do assessor. Este mapa diz, para cada página do Hub que o bot investor abre, para que ela serve, como chegar e como atender os pedidos que ela responde. Quando o Hub mudar de layout, corrija aqui.

Cada seção `## <tela>` é uma página, e nenhuma outra seção usa `##`. Skill do investor cita página pela palavra "tela" seguida do nome da seção entre crases, como em tela `Prateleira de renda fixa`; o `check.py` recusa nome citado assim que não seja seção deste arquivo.

Regras de toda página:

- Clique só no que a página lista em "Permitido". O resto não se clica, mesmo que pareça inofensivo. "Proibido" nomeia só o que se confunde com controle permitido ou não tem texto na tela.
- Nunca clique em "Comprar", "Investir", "Investir em lote", "Aplicar", "Resgatar", "Reservar", "Solicitar", "Enviar ordem", "Nova contratação", "Avise-me", "Boletar", "Confirmar", "Enviar", "Assinar", no menu "Ordens" do topo, em ícone "$" com seta nem em estrela (ela favorita).
- Página que lista clientes do assessor (posições, movimentações, extratos, pendências) fica fora do mapa. Cliente só se abre pela tela `Busca de cliente`.
- Aviso que cobre a página ao abrir: feche no "×". Não marque "Não aparecer novamente".
- Tela de login: pare e peça ao assessor que entre. Nunca digite senha, token nem código.

Como cada pedido é atendido (o "Meio" de cada pedido):

- **export**: o bot clica no botão de exportar da página e passa o arquivo baixado (`.xlsx`) ao script que lê o export. O mapa diz o botão, o nome do arquivo quando conferido e as colunas que o pedido usa. Número sai só daqui.
- **menu**: o bot lê os nomes de menu, abas e botões para dizer o que a página oferece. Não sai número.
- **sem meio**: a página não tem export. O bot pode citar o que é texto na tabela (nome, tipo, estratégia, situação), mas nenhum número (taxa, prazo, valor, data). Pedido que depende de número ("taxa abaixo de 1%", "vence em 2027") recebe a resposta de que o dado está na página e o bot não o lê dali.

Pedido que não está na lista abaixo: diga ao assessor que o mapa não cobre e não navegue fora dele.

Pedidos que o mapa cobre:

- Principais taxas de renda fixa: tela `Prateleira de renda fixa`, aba "Destaques". Meio: export.
- Títulos de renda fixa disponíveis (CDB, LCA, LCI, crédito privado, títulos públicos): tela `Prateleira de renda fixa`, aba do tipo. Meio: export.
- Ofertas públicas de renda fixa (debêntures em reserva): tela `Prateleira de renda fixa`, aba "Ofertas Públicas". Meio: sem meio.
- Fundos cetipados com estoque: tela `Prateleira do secundário`, aba "Cetipados". Meio: export.
- Fundos abertos disponíveis: tela `Fundos de investimento`. Meio: export.
- Ofertas de fundos listados e FII (IPO): tela `Fundos listados`. Meio: sem meio.
- COE disponíveis: tela `COE`. Meio: sem meio.
- Produtos estruturados disponíveis: tela `Estruturados`. Meio: export.
- Carteiras administradas disponíveis: tela `Carteiras administradas`. Meio: export.
- Planos de previdência disponíveis: tela `Previdência`. Meio: sem meio.
- O que dá para fazer numa página (Investimento Global, Renda Variável, qualquer outra): a seção da página. Meio: menu.
- Saldo, posição e perfil de um cliente: tela `Busca de cliente` e depois tela `Posição consolidada`. Meio: export para saldo e posição; o perfil é texto do card.

## Busca de cliente

Abre um cliente pela conta.

- Onde: caixa "Buscar cliente, código ou página", no alto de toda página do Hub, à esquerda.
- Conferida em: 01/12/2026.
- Trava: digite só a conta pedida. O resultado aparece embaixo da caixa, em "Clientes encontrados", num card com o nome e a linha "Código: <conta>". Clique no nome só se o "Código" for igual à conta pedida. O clique abre a tela `Posição consolidada`.

Permitido: a caixa; o nome no card com o "Código" certo.

Proibido: a lista "Clientes pesquisados recentes", que abre ao clicar na caixa, antes de digitar (são outros clientes); "Limpar todos", no pé dessa lista; a caixa "Buscar Cliente" do menu lateral "Clientes", que abre listando outros clientes.

## Posição consolidada

Carteira, saldo e perfil de um cliente.

- URL: `https://hub.xpi.com.br/new/posicao-consolidada/#/<conta em base64>`. Entre pela tela `Busca de cliente`, não pela URL.
- Conferida em: 01/12/2026.
- Trava: no card do alto, o primeiro campo, "Cód. Cliente", é a conta aberta. Confira que é a conta pedida antes de ler qualquer coisa. O perfil do cliente é o campo "Suitability", na mesma linha: é texto e se lê do card.
- Export: "Baixar Excel", na barra acima da lista de posições (a que começa com "Atualizado em:"). Saldo e posição saem dele, não dos números do card. Formato do arquivo não conferido: até ser, saldo e posição não têm meio.

Permitido: "Baixar Excel"; o ícone de atualizar ao lado de "Atualizado em:".

Proibido: "Fazer retirada", na mesma barra; o ícone de envelope (envia relatório por e-mail), o ícone de download sem texto (PDF) e "XPerformance", também na barra; os ícones "$" da coluna "Aplicar/Resgatar".

## Prateleira de renda fixa

Títulos de renda fixa à venda: bancários, crédito privado, públicos e ofertas públicas.

- URL: `https://hub.xpi.com.br/new/renda-fixa/#/produtos/<aba>`. Pelo menu lateral: "Investimento" › "Renda Fixa" (abre em "Destaques") ou "Ofertas Públicas RF" (abre em "Ofertas Públicas").
- Conferida em: 01/12/2026.
- Abas, abaixo do título "Produtos":
  - "Destaques" (`destaques`): "Melhores taxas por vencimento", a melhor taxa por prazo de cada indexador. Os botões de "Indexador:" ("Pré-Fixado", "IPC-A", "% CDI", "CDI+") trocam a tabela.
  - "Emissão Bancária" (`emissao-bancaria`): CDB, LCA, LCI, LCD.
  - "Crédito Privado" (`credito-privado`): CRI, CRA, debêntures, CPR.
  - "Títulos Públicos" (`titulos-publicos`): NTN-B, NTN-F, LTN.
  - "Ofertas Públicas" (`ofertas-publicas`): "Ofertas disponíveis" (em reserva, com "Fim reserva" e "Taxa Teto") e "Ofertas finalizadas".
  - "Letras Fin./LIG", "Tesouro Direto", "Bonds", "Treasuries", "CDs": não conferidas.
- Menu do topo além de "PRODUTOS": ferramentas e posições da carteira de clientes do assessor, fora do mapa.

Pedidos:

- Principais taxas: aba "Destaques", ícone de download (o do meio dos três à direita de "Indexador:"). Baixa `produtos-renda-fixa-melhores-taxas.xlsx`, com todos os ativos, não só as linhas da tela. Principal é a maior "Tax.Máx" de cada par "Indexador" e "Vértice" (o prazo, como "1 ano"). Meio: export.
- Títulos de um tipo: a aba do tipo e o ícone de download (o do meio dos três à direita de "Buscar ativo"). Baixa `produtos-renda-fixa-<aba>.xlsx` com a aba aberta; colunas "Ativo", "Indexador", "Vencimento", "Tax.Mín", "Tax.Máx", "Rating", "Isento", "Público", "Qtd Mín." e outras. Não traz "PU" nem "Qtd. Disp.". Conferido em "Emissão Bancária". Meio: export.
- Ofertas públicas ativas: aba "Ofertas Públicas", tabela "Ofertas disponíveis" (a de cima). Não tem export. Meio: sem meio: o bot cita o nome de cada oferta e o "Tipo de investidor".

Permitido: as abas conferidas; o ícone de download; o ícone de recarregar (setas em círculo), o último dos três; os botões de "Indexador:" em "Destaques".

Proibido: o ícone "$" com seta em cada linha ("Investir"); "Reservar" e o ícone de download "Baixar alocação" em "Ofertas Públicas"; a caixa "Pesquisar cliente", abaixo do título; o primeiro dos três ícones (dois retângulos), que muda as colunas.

## Compromissada reversa

Simulação de compromissada reversa para um cliente.

- URL: `https://hub.xpi.com.br/new/renda-fixa/#/compromissada-reversa/simular`. Pelo menu lateral: "Investimento" › "Compromissada Reversa".
- Conferida em: 01/12/2026.
- Abas "Simular", "Acompanhar" e "Saber mais". "Simular" pede um cliente ("Pesquise um cliente Unique, Private, General - PJ, para simular"), e "Acompanhar" mostra operações de clientes: as duas ficam fora do mapa.

Pedidos: o que é e como funciona: aba "Saber mais". Meio: menu.

Permitido: aba "Saber mais".

## Fundos de investimento

Fundos abertos à venda.

- URL: `https://hub.xpi.com.br/new/fundos-de-investimento`. Pelo menu lateral: "Investimento" › "Fundos de Investimento". Abre em "Lista de Fundos".
- Conferida em: 01/12/2026.
- Menu do topo: "Lista de Fundos" (esta página); "Mercado Secundário" › "Prateleira" (a tela `Prateleira do secundário`); "Movimentações", "Posições", "Extratos", "Compensação de Fundos" e "Comissões" são da carteira de clientes do assessor, fora do mapa.
- "Lista de Fundos": cards "Destaques" no alto e a tabela "Todos os Fundos" (fundo, aplicação mínima, cotização e liquidação de resgate, ROA, rentabilidade 12 meses, risco).

Pedidos: fundos disponíveis: ícone de download, o do meio dos três à direita da linha de "Filtros". Formato do arquivo não conferido. Meio: export.

Permitido: o ícone de download; o ícone de recarregar, o último dos três; "Mercado Secundário" › "Prateleira".

Proibido: "Investir" nos cards e "Investir em lote", no alto da tabela.

## Prateleira do secundário

Cotas de fundos fechados (FII, FIAgro, FIDC, FIP, FI-Infra) à venda no mercado secundário da XP.

- URL: `https://hub.xpi.com.br/new/fundos-de-investimento#/secundario/prateleira`. Pelo menu: tela `Fundos de investimento` › "Mercado Secundário" › "Prateleira".
- Conferida em: 01/12/2026.
- Abas do bloco "Todos os fundos": "Cetipados", "Portfólio Renda+", "Alternativos", "Revolvência" e "Todos". Cada fundo tem duas fontes de oferta: estoque XP e estoque de clientes que puseram cotas à venda.

Pedidos: fundos com estoque: aba da família e "Exportar", à direita da linha da caixa "Buscar por fundo". Baixa `mercado-secundario-DD-MM-AAAA.xlsx` com a aba aberta; as colunas têm nomes internos em inglês (`fundName` é o nome do fundo). Um fundo tem estoque quando `stockOfTreasuryQuotas` (estoque XP) ou `stockOfPeerToPeerQuotas` (estoque de clientes) é maior que zero; o deságio vem com o sinal trocado em relação à tela. Na tela, o botão "Avise-me" no lugar de "Comprar" marca estoque zerado. Meio: export.

Permitido: as cinco abas; "Exportar"; "Atualizar".

Proibido: "Material para cliente", no alto do bloco, que também baixa arquivo mas não é a tabela; "Colunas", entre a busca e o "Exportar", que muda o que o export traz.

## Fundos listados

Ofertas públicas (IPO) de fundos listados e cetipados.

- URL: `https://hub.xpi.com.br/new/fundos-listados/#/oferta-publica`. Pelo menu lateral: "Investimento" › "Fundos Listados". O título da página é "Ofertas Públicas".
- Conferida em: 01/12/2026.
- Menu do topo: "Emissões" (esta página), "Central de ordens", "Reinvestimento de proventos", "Direito de subscrição". Os três últimos são de ordens e clientes, fora do mapa.
- "Ofertas disponíveis": abas "Disponíveis", "Reservadas", "Encerradas", com ativo, nome da oferta, risco, tipo, fee, data final e data de liquidação.

Pedidos: ofertas abertas: aba "Disponíveis". Não tem export. Meio: sem meio.

Permitido: as abas "Disponíveis", "Reservadas" e "Encerradas"; o ícone de recarregar.

Proibido: "Solicitar" nos cards de destaque.

## Renda variável

Portal de renda variável: produtos, research e campanhas.

- URL: `https://hub.xpi.com.br/new/renda-variavel/#/conteudos/home`. Pelo menu lateral: "Investimento" › "Renda Variável".
- Conferida em: 01/12/2026.
- Menu do topo, com o que cada item oferece:
  - "HOME RV" (esta página): destaques do mês, explicação dos produtos (robôs de trading, termo de ações, carteira recomendada, trade idea), "Relatórios Research" (busca de relatório por ativo), "Campanhas Renda Variável" e calendário de eventos.
  - "PRODUTOS": Carteira Recomendada, Robôs de Trading, Trade Idea, Aluguel de Ações e Custódia Remunerada, Termos de Ações, Emissões (ofertas públicas e subscrição de ações), Follow Idea.
  - "DASHBOARD RV", "MAPA RV", "HUB BROKER", "POSIÇÃO", "OPERACIONAL", "CENTRAL DE ORDENS", "ÁREA TRADER": carteira, ordens e operação de clientes, fora do mapa.

Pedidos: o que a renda variável oferece: os itens acima. Meio: menu. As páginas de "PRODUTOS" não foram abertas.

Permitido: nada além de ler a página.

## Investimento global

Produtos internacionais e a operação offshore dos clientes.

- URL: `https://hub.xpi.com.br/new/mercado-internacional#/dashboard`. Pelo menu lateral: "Investimento" › "Investimento Global".
- Conferida em: 01/12/2026.
- Menu do topo, com o que cada item oferece:
  - "Prateleira": Renda Variável - Equity (ações globais, Nasdaq, NYSE), Renda fixa - Bonds, Renda fixa - Tesouro (Treasuries), Renda fixa - CDs, Fundos de Investimento (gestoras americanas), Notas estruturadas, UCITS ETFs. Cada item abre uma página própria, não conferida.
  - "Conteúdos e Dúvidas": Entenda o IR (declaração de ativos internacionais), Dúvidas, Expert.
  - "Dashboard" (esta página), "Clientes", "Câmbio", "Portabilidade", "Operações", "Relatórios": dados de clientes do assessor, fora do mapa. A página abre no "Dashboard", que lista contas de clientes com pendência: não leia, vá direto ao menu do topo.

Pedidos: o que dá para fazer no investimento global: os itens acima, já escritos aqui; o bot nem precisa abrir a página. Meio: menu.

Permitido: abrir os menus "Prateleira" e "Conteúdos e Dúvidas" para ler os itens. Não clique nos itens de dentro: as páginas deles não foram conferidas.

## XP US

Busca de clientes com conta XP US. Só tem o menu "CLIENTS" e a busca de cliente: fora do mapa.

- URL: `https://hub.xpi.com.br/new/xp-us#/customer`. Conferida em: 01/12/2026.

## COE

Certificados de operações estruturadas à venda.

- URL: `https://hub.xpi.com.br/new/coe`. Pelo menu lateral: "Investimento" › "COE". Abre em "PRATELEIRA".
- Conferida em: 01/12/2026.
- Menu do topo: "PRATELEIRA" (esta página); "POSIÇÕES", "ORDENS", "DASHBOARD", "SECUNDÁRIO" e "CRÉDITO", fora do mapa.
- Cards de destaque no alto e uma tabela com descrição, estratégia, classe, prazo, risco, resgate antecipado e ROA. Botões "Primário" e "Secundário" acima da tabela.

Pedidos: COE disponíveis ou de uma estratégia: a tabela, colunas "Ativos", "Descrição" e "Estratégia". Não tem export. Meio: sem meio: o bot cita nome e estratégia, sem prazo, ROA nem taxa.

Permitido: "Primário" e "Secundário".

Proibido: "Enviar ordem" nos cards.

## Estruturados

Produtos estruturados de renda variável à venda.

- URL: `https://hub.xpi.com.br/new/produtos-estruturados`. Pelo menu lateral: "Investimento" › "Estruturados". Abre em "Prateleira".
- Conferida em: 01/12/2026.
- Menu do topo: "Prateleira" (esta página), "Posição", "Central De Ordens", "Cotações", "Relatórios", "Mapa De Oportunidade". Os outros não foram conferidos.
- Botões "Encarte" e "Exclusivos" e a tabela com ticker, ROA, preço, clearing, encerramento e categoria.

Pedidos: estruturados disponíveis: ícone de download, o do meio dos três ícones ao lado de "Encarte" e "Exclusivos". Formato do arquivo não conferido. Meio: export.

Permitido: "Encarte" e "Exclusivos"; o ícone de download; o ícone de recarregar, o último dos três.

## Carteiras administradas

Carteiras administradas que o cliente pode contratar.

- URL: `https://hub.xpi.com.br/new/carteiras-administradas#/`. Pelo menu lateral: "Investimento" › "Carteiras Administradas".
- Conferida em: 01/12/2026.
- Menu do topo: "CARTEIRAS ADMINISTRADAS" (esta página); "ACOMPANHAMENTO" e "MOVIMENTAÇÕES", fora do mapa.
- "Lista de carteiras disponíveis": carteira, perfil, aplicação mínima, taxa de administração, taxa de performance, benchmark, objetivo de retorno e volatilidade alvo.

Pedidos: carteiras disponíveis: "Exportar", na linha da busca. Formato do arquivo não conferido. Meio: export.

Permitido: "Exportar"; o ícone de recarregar ao lado de "Dados atualizados".

Proibido: a caixa "Código do cliente"; o ícone "$" da coluna "Ações".

## Clubes

Clubes de investimento administrados pela XP, só para parceiros que têm clube. Abre com o aviso "Área Exclusiva Clubes de Investimentos". O escritório não tem clube listado: fora do mapa.

- URL: `https://hub.xpi.com.br/new/clubes`. Conferida em: 01/12/2026.

## Previdência

Planos de previdência à venda.

- URL: `https://hub.xpi.com.br/new/previdencia-home/acquisition/funds`. Pelo menu lateral: "Investimento" › "Previdência". Abre com um aviso promocional: feche no "×".
- Conferida em: 01/12/2026.
- Abas: "LISTA DE FUNDOS" (esta); "ACOMPANHAMENTO DE MOVIMENTAÇÕES", "POSIÇÃO DOS CLIENTES" e "RESGATE", fora do mapa. No alto à direita, "Simulador de PGBL" e "Guia de Prev", não conferidos.
- "PLANOS DISPONÍVEIS DE PREVIDÊNCIA": plano, aplicação mínima, taxa de administração, ROA, risco e rentabilidade (mês, ano, 12 meses).

Pedidos: planos disponíveis: a tabela, coluna "Nome do Plano" (com a categoria embaixo). Não tem export. Meio: sem meio: o bot cita nome e categoria; filtro por taxa ou rentabilidade não sai.

Permitido: nada além de ler a página.

Proibido: "Nova contratação"; as caixas de seleção à esquerda de cada plano.
