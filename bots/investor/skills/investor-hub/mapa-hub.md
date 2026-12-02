# Mapa do Hub

O Hub XP (`https://hub.xpi.com.br`) é o sistema do assessor. Este mapa diz, para cada página do Hub que o bot investor abre, para que ela serve, como chegar e como atender os pedidos que ela responde. Quando o Hub mudar de layout, corrija aqui. O CRM do assessor é outro site (Salesforce), aberto pelo menu do Hub numa aba nova: está na tela `CRM`.

Cada seção `## <tela>` é uma página, e nenhuma outra seção usa `##`. Skill do investor cita página pela palavra "tela" seguida do nome da seção entre crases, como em tela `Prateleira de renda fixa`; o `check.py` recusa nome citado assim que não seja seção deste arquivo.

Regras de toda página:

- Clique só no que a página lista em "Permitido". O resto não se clica, mesmo que pareça inofensivo. "Proibido" nomeia só o que se confunde com controle permitido ou não tem texto na tela.
- Nunca clique em "Comprar", "Investir", "Investir em lote", "Aplicar", "Resgatar", "Reservar", "Solicitar", "Enviar ordem", "Nova contratação", "Avise-me", "Boletar", "Confirmar", "Enviar", "Assinar", no menu "Ordens" do topo, em ícone "$" com seta nem em estrela (ela favorita). Exceção: "Solicitar download" e "Finalizar solicitação" na tela `Relatórios operacionais`, que pedem relatório, não ordem.
- No CRM, o bot grava só as ações que as telas `CRM` e `Prioridades do CRM` listam em "Ações", e só a pedido do assessor. Antes de salvar, confirmar com o assessor ou gravar direto é escolha dele, na configuração do bot; sem essa escolha, o bot mostra o que vai gravar (cliente e conta, ou lead, e cada campo preenchido) e salva só depois do sim. Sem o sim, sai do formulário sem salvar, no "Cancelar" ou no "×". O bot preenche só os campos que o pedido traz e nunca "Atividade com recorrência", "Repetir", "Criar um compromisso no seu Outlook", "Salvar e Criar" nem o "+" que acrescenta outra oportunidade. A configuração do bot traz o código e o nome do assessor: "Atribuir à" (ou "Atribuído a") vem preenchido com um nome; se não for o do assessor, o bot para e pergunta (trocar não foi conferido). Cliente em "Conta", "Conta financeira" ou "Relativo a": o bot digita o número da conta pedida; se o resultado não mostrar esse número, para e pergunta (as buscas não foram conferidas).
- Resultado de cada ação do CRM: formulário que continua aberto com mensagem de erro, o bot sai sem salvar e repassa a mensagem (`falhou`). Formulário que fecha: o bot procura o registro onde a ação diz (lugar não conferido); achou, `feito`; não achou, `salvo, não confirmado`, e não salva de novo. Pedido com várias ações: uma por vez, na ordem do pedido; no primeiro `falhou`, para; a resposta traz uma linha por ação (`feito`, `salvo, não confirmado`, `falhou` ou `não tentado`).
- Página que lista clientes do assessor (posições, movimentações, extratos, pendências) fica fora do mapa. Cliente só se abre pela tela `Busca de cliente`. Dado da carteira inteira sai só dos arquivos da tela `Relatórios operacionais`, lidos pelo script, nunca da tela. Painel aberto pela tela `Painéis e relatórios` mostra contas de clientes: dele o bot lê só abas e títulos. Toda lista e todo card da tela `CRM` são de clientes ou leads: deles o bot lê só os nomes de abas, listas, colunas e botões, nunca as linhas nem os cards. Exceções: a tela `Prioridades do CRM`, que o bot lê inteira, e a linha ou o card do registro que o bot acabou de gravar, lido para conferir a gravação.
- Aviso que cobre a página ao abrir: feche no "×" (no CRM, "Fechar"). Não marque "Não aparecer novamente" (no CRM, "Não mostrar novamente").
- Tela de login ou de verificação de identidade (no CRM, "Registre seu celular"): pare e peça ao assessor que passe dela. Nunca digite senha, token nem código, e não clique nos links dessa tela.

Como cada pedido é atendido (o "Meio" de cada pedido):

- **export**: o bot clica no botão de exportar da página e passa o arquivo baixado (`.xlsx`) ao script que lê o export. O mapa diz o botão, o nome do arquivo quando conferido e as colunas que o pedido usa.
- **tela**: o bot lê o número do texto da página, nos campos que a seção diz, e cita junto a data que a página dá para ele. Fora das seções com este meio, número sai só do export.
- **menu**: o bot lê os nomes de menu, abas e botões para dizer o que a página oferece. Não sai número.
- **ação**: o bot preenche o formulário que a seção diz e salva, pela regra de gravação do CRM acima.
- **sem meio**: a página não tem export que o script leia. O bot pode citar o que é texto na tabela (nome, tipo, estratégia, situação), mas nenhum número (taxa, prazo, valor, data). Pedido que depende de número ("taxa abaixo de 1%", "vence em 2027") recebe a resposta de que o dado está na página e o bot não o lê dali.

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
- O que os painéis de relatório mostram: tela `Painéis e relatórios`. Meio: menu.
- Curva DI e de juro real, agenda de juros e vencimentos previstos dos clientes, ágios: tela `Painéis e relatórios`, painel "Renda Fixa". Meio: sem meio: o bot diz o painel e a aba onde o dado está e que não lê número de painel.
- Saldo em conta dos clientes hoje e o que entra ou sai em D+1 a D+3: tela `Relatórios operacionais`, "Saldo Consolidado". Meio: export.
- Quem tem um ativo, fundo ou emissor; o que vence num mês; a carteira de um cliente por produto e fator de risco: tela `Relatórios operacionais`, "Diversificação". Meio: export.
- Perfil, segmento, suitability, patrimônio e captação do mês de cada cliente: tela `Relatórios operacionais`, "Positivador". Meio: export.
- Entradas e saídas de dinheiro no último dia atualizado: tela `Relatórios operacionais`, "Captação". Meio: export.
- Contas habilitadas, ativadas, reativadas ou evadidas no último dia atualizado: tela `Relatórios operacionais`, "Contas". Meio: export.
- Saldo, posição e perfil de um cliente: os três relatórios acima filtrados pela conta pedida. A tela `Posição consolidada` também mostra o perfil no card. Meio: export.
- O que o CRM oferece (prioridades do dia, clientes, leads, oportunidades, tarefas, agenda, relatórios): tela `CRM`. Meio: menu.
- Quem contatar hoje e por quê; clientes com saldo parado, revisão anual ou boas-vindas pendente; NET, saldo e último relacionamento de um cliente dessa lista: tela `Prioridades do CRM`. Meio: tela.
- Aniversariantes, leads e oportunidades em aberto ou atrasados, tarefas do dia, metas e régua de relacionamento: tela `CRM`, a aba e a lista que a seção indica para cada um. Meio: menu: o bot diz onde está e não lê as linhas nem os cards.
- Registrar o contato com um cliente da lista de prioridades (canal, tipo, detalhes, se cada atividade crítica foi tratada ou reagendada), com oportunidade, tarefa ou lead indicado junto: tela `Prioridades do CRM`, "Registrar relacionamento". Meio: ação.
- Criar tarefa, compromisso na agenda, oportunidade ou lead: tela `CRM`, "Ações". Meio: ação.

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
- Export: "Baixar Excel", na barra acima da lista de posições (a que começa com "Atualizado em:"). A tela `Central de downloads` lista pedidos "Relatório de Posição Consolidada - <conta>", categoria "ConsolidatedPosition", que provavelmente vêm desse botão. Formato do arquivo não conferido: até ser, saldo e posição saem da tela `Relatórios operacionais`, não daqui nem dos números do card.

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

- Principais taxas: aba "Destaques", ícone de download (o do meio dos três à direita de "Indexador:"). Baixa `produtos-renda-fixa-melhores-taxas.xlsx`, com todos os ativos, não só as linhas da tela. Principal é a maior "Tax.Máx" de cada par "Indexador" e "Vértice" (o prazo, como "1 ano"). O arquivo tem as colunas do da aba "Emissão Bancária" (abaixo), sem as de segmento ("Tax.Máx - Digital" e afins) e com "Vértice"; o tipo do título (CDB, LCA, CRI...) provavelmente está em "Instrumento" (valores não conferidos). Meio: export.
- Títulos de um tipo: a aba do tipo e o ícone de download (o do meio dos três à direita de "Buscar ativo"). Baixa `produtos-renda-fixa-<aba>.xlsx` com a aba aberta; colunas "Ativo", "Instrumento", "Indexador", "Vencimento", "Tax.Mín", "Tax.Máx", "Rating", "Isento", "Público", "Qtd Mín." e outras. Não traz "PU" nem "Qtd. Disp.". Conferido em "Emissão Bancária". Meio: export.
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

## Relatórios operacionais

Relatórios em Excel da carteira de clientes do escritório: saldo, posição por ativo, perfil, captação e contas.

- URL: `https://hub.xpi.com.br/new/relatorios-de-operacoes#/v2`. Abra pela URL. O título da página é "Relatórios Operacionais".
- Conferida em: 01/12/2026.
- Cinco cards, cada um com "Última atualização", "Recorrência" e "Solicitar download": "Captação", "Contas", "Diversificação", "Positivador" (D-1) e "Saldo Consolidado" (D-0).
- "Solicitar download" abre a gaveta "Solicitação de downloads", com "Tipo de relatório", "Escritório", "Período" e "Adicionar". "Saldo Consolidado" não tem "Escritório" nem "Período": a linha adicionada mostra a data de hoje, com um ícone de alerta não conferido. Nos outros, "Período" já vem com o último dia atualizado; não mude "Período" nem "Escritório" (o seletor de data não foi conferido).
- Passo a passo: "Solicitar download" no card do relatório, "Adicionar", "Finalizar solicitação". A gaveta vira "Confirmação" ("Download automático no navegador") e o arquivo chega na pasta de downloads (conferido com "Captação", que chegou em segundos). Peça um relatório por vez: com vários na mesma solicitação, o navegador baixa só o primeiro, e os outros ficam na tela `Central de downloads`.
- Todo arquivo é `.xlsx` com uma aba e cabeçalho na linha 1, e traz o escritório inteiro: o script filtra pela coluna "Assessor" ou pela conta pedida.
- O dado é de uma data só: o "Ref.DD.MM.AA" do nome do arquivo (no "Saldo Consolidado", o dia do pedido). Cite essa data junto com o número. Se o assessor pediu outro dia ("ontem") e o "Ref." é outro, diga a data do arquivo e que é o último dia atualizado.
- O código do assessor que filtra a carteira vem da configuração do bot, não deste mapa. Sem ele, o bot pergunta antes de responder por cliente. Os acentos vêm quebrados no próprio arquivo, no cabeçalho e nos valores ("NÃO INFORMADO" chega com um caractere estranho no lugar do "Ã"): o script acha a coluna pela posição ou pelo nome sem acento.

Pedidos (o arquivo e as colunas que cada um usa):

- Saldo em conta: "Saldo Consolidado", arquivo `Codigo_<usuário>_RelatorioSaldoConsolidado_AAAAMM.xlsx`, uma linha por conta. Colunas "Conta", "Cliente" (texto com o nome), "Assessor", "D0", "D+1", "D+2", "D+3", "Total". "D0" é o saldo de hoje; "D+1" a "D+3", provavelmente o que liquida nos dias seguintes; "Total", provavelmente a soma (os dois últimos não conferidos). Meio: export.
- Posição por ativo: "Diversificação", arquivo `diversificacao - <escritório> - Ref.DD.MM.AA.xlsx`, uma linha por cliente e ativo. Colunas "Assessor", "Cliente", "Produto" (Renda Fixa, Fundos, Previdência, Renda Variável, Tesouro Direto e outros), "Sub Produto" (Emissão Bancária, Crédito Privado, Título Público, Letra Financeira, Fundo Imobiliário, FIDC, Ação e outros), "CNPJ Fundo", "Fator de Risco" (Pós-Fixado, Pré-Fixado, Inflação, Multimercados, Alternativos, Fundos Listados, Renda Variável e as globais), "Ativo" (nome do papel; não conferido se traz o tipo, como "CRA"), "Emissor", "Data de Vencimento", "Quantidade", "NET". Meio: export.
- Perfil e números do mês por cliente: "Positivador", arquivo `positivador - <escritório> - Ref.DD.MM.AA.xlsx`, uma linha por cliente, com alguns clientes repetidos (causa não conferida). Colunas "Assessor", "Cliente", "Segmento", "Suitability", "Status", "Data de Nascimento", "Net Em M", net por classe ("Renda Fixa", "Fundos", "Renda Variável", "Previdência" e outras), captação ("Captação Bruta em M", "Resgate em M", "Captação Líquida em M") e receita do mês. Meio: export.
- Movimentos de dinheiro: "Captação", arquivo `captacao - <escritório> - Ref.DD.MM.AA.xlsx`, uma linha por movimento. Colunas "Assessor", "Cód do Cliente", "Tipo de Captação" (TED, RF e CEX no dia conferido), "Captação" (negativa na saída), "Segmentação Cliente", "Data". Meio: export.
- Eventos de conta: "Contas", arquivo `contas - <escritório> - Ref.DD.MM.AA.xlsx`. Colunas "Conta", "Assessor", "Faixa PLD", "Tipo" (Habilitacao, Ativacao, Reativacao e Evasao no dia conferido), "Conta Ativada", "Data". Meio: export.

Permitido: "Solicitar download"; "Tipo de relatório"; "Adicionar"; a lixeira de uma linha adicionada; "Finalizar solicitação"; "Voltar"; "Ir para a central de downloads"; "FAQ".

## Central de downloads

Arquivos que o usuário pediu ao Hub nas últimas 24 horas.

- URL: `https://hub.xpi.com.br/new/central-de-downloads`. Pela tela `Relatórios operacionais`, "Ir para a central de downloads", na "Confirmação". O título da página é "Meus downloads".
- Conferida em: 01/12/2026.
- Tabela com "Nome" (como "Relatório Positivador - Ref.30/11"), "Categoria", "Solicitação", "Expiração" (24 horas depois), "Status" ("Finalizado", "Expirado") e o ícone de download no fim de cada linha. A lista também guarda extratos e posições de clientes pedidos em outras páginas.

Pedidos: baixar um relatório que não chegou sozinho: a linha com o "Nome" do relatório pedido e a "Solicitação" da hora do pedido, "Status" "Finalizado", ícone de download. Meio: export.

Permitido: o ícone de download da linha do relatório que o bot acabou de pedir; "Status do download", "Data de solicitação", "Buscar" e "Limpar"; o ícone de atualizar.

Proibido: o ícone de download de qualquer outra linha (extratos e posições de clientes).

## Painéis e relatórios

Catálogo de painéis gerenciais do escritório (captação, receita, produtos, rotina do assessor).

- URL: `https://hub.xpi.com.br/new/relatorios/#/`. Pelo menu lateral: "Gestão" › "Painéis e Relatórios".
- Conferida em: 01/12/2026.
- 33 cards, cada um com nome, categoria, descrição e "Acessar", que abre o painel numa aba nova. O bot pode abrir um painel para ler as abas, os botões de página e os títulos. Os painéis mostram tabelas por conta do escritório inteiro: o bot não lê essas tabelas. Feche a aba do painel ao terminar. Busca "Digite sua busca" e categorias "Gestão de Resultados", "Produtos", "Gestão da Rotina" e "Incentivos". Paginação no pé, com "Registros Visualizados".
- Quase todo painel é Power BI: abas de página no rodapé do painel ou botões no topo, filtros no alto e a data do dado no cabeçalho ("Atualização: D-1", "Última atualização dos dados"). Há painel com dado de meses atrás.
- Painéis abertos na conferência:
  - "Renda Fixa": abas "Sumário", "Fluxo", "Custódia", "Rentabilidade Custódia", "Concentração Risco", "Ágios", "Compromissadas", "Agenda de Eventos" (juros e vencimentos previstos por conta), "[Beta] Mercado CP Sec" (crédito privado no secundário institucional), "Curvas Futuras" (curva DI e juro real).
  - "Fundos de Investimento": botões "Home", "Custódia", "Captação", "Base Custódia", "Base Captação", "Chamada de Capital", "Radar Fundos Fechados" (lâmina de um fundo fechado, com links do regulamento e do relatório gerencial).
  - "Renda Variável": abas "Sumário", "Selo Referência RV Assessorado", "Corretagem", "Custódia", "Outras Receitas", "Carteira Recomendada", "Controle de Garantias", "Custódia Remunerada".
  - "Balcão de Fundos": notas de adesão do assessor a cetipados e listados. Não mostra estoque de fundo: estoque está na tela `Prateleira do secundário`.

Pedidos: o que um painel mostra: o nome e a descrição do card; para as abas, "Acessar" no card e a leitura do rodapé ou dos botões do topo (nos quatro acima, as abas já estão escritas). Meio: menu. Número de painel: sem meio. O "Exportar dados" do Power BI baixa um `.xlsx` protegido que só o Excel com a conta corporativa abre, e o script não lê.

Permitido: a busca; as categorias; a paginação; "Acessar"; as abas e os botões de página de um painel aberto.

Proibido: o ícone "..." de cada gráfico ou tabela do painel, que abre "Exportar dados".

## CRM

CRM do assessor (Salesforce): prioridades de contato do dia, clientes, leads, oportunidades, tarefas e agenda.

- Endereço: `https://assessorxp.lightning.force.com/lightning/page/home`. Entre pelo menu lateral do Hub: "Conteúdos e Atalhos" › "ATALHOS" › "CRM", que abre o CRM numa aba nova. Dentro dele, cada aba tem URL própria (`/lightning/o/Account/home`, `/lightning/n/Tela_de_Prioridades`). Feche a aba do CRM ao terminar.
- Conferida em: 02/12/2026.
- O bot usa o login do próprio assessor: o que ele grava fica no nome do assessor, e "Ver como" e "Atribuir à" abrem nele.
- Ao entrar podem aparecer "Registre seu celular" (pare, como na tela de login) e avisos de funcionalidade nova (feche em "Fechar").
- Barra do app, no alto, com o que cada aba oferece:
  - "Início": "Minhas metas" do assessor (clientes com contato, atividades críticas, Expert Allocation, tarefas e campanhas, de hoje e da semana anterior), "Enquadramento do mês" (aderência à régua de relacionamento, atividades vencidas sem tratativa), "Leads mapeados" e "Oportunidades mapeadas" por etapa.
  - "Tela de Prioridades": a tela `Prioridades do CRM`.
  - "Contas" (os clientes): listas prontas, trocadas no seletor ao lado do título, como "Minhas Contas", "Clientes aniversário Hoje", "Base Ativação", "Base Habilitação", "Envios previstos NPS" e "Contas para oportunidades". "Minhas Contas" mostra só a carteira do assessor logado, com relacionamento, nome, conta, contato, patrimônio, share of wallet, classificação e saldo em conta. "Todas as Contas" não foi conferida.
  - "Leads": listas por situação, como "Meus Leads abertos", "Meus Leads com atividades hoje", "Meus Leads com relacionamento atrasado", uma "Meus Leads com status" por etapa e "Meus Leads perdidos".
  - "Oportunidades": listas como "Minhas Oportunidades abertas", "Minhas Oportunidades Atrasadas", "Fechando neste mês", "Oportunidades Estagnadas" e uma por tipo de produto ("Tipo - Aportes", "Tipo - Crédito", "Tipo - Seguros" e outras).
  - "Tarefas": listas de tarefas abertas, atrasadas, do dia, delegadas e recorrentes. "Calendário": agenda semanal do assessor. "Contatos": listas de contatos.
  - "Relatórios" e "Painéis": relatórios e painéis do Salesforce, em pastas como "Indicadores Assessor" e "Acompanhamento de Oportunidades". No relatório conferido, o menu não tinha "Exportar" e o corpo ficava num quadro que a leitura de texto não alcançou. Painéis não conferidos.
  - "Configurações do Escritório": sem permissão para o usuário conferido. "Chatter" e a página de um cliente: não conferidos.

Pedidos (o bot diz a aba e a lista; não lê linhas nem cards, e nenhum número sai daqui). Meio: menu.

- Aniversariantes do dia: "Contas", lista "Clientes aniversário Hoje".
- Leads ou oportunidades em aberto, atrasados ou de um tipo: "Leads" ou "Oportunidades", a lista da situação.
- Tarefas do dia ou atrasadas: "Tarefas", a lista.
- Metas e régua de relacionamento: "Início".

Ações (formulários abertos e cancelados na conferência; nada foi salvo, e onde o registro aparece depois é suposição). Meio: ação.

- Nova tarefa: aba "Tarefas", o botão de seta ao lado do título da lista, "Nova tarefa". Abre "Criar Tarefa": "Assunto", "Atribuir à" e "Data da tarefa" obrigatórios (marcados com "*"); "Conta" (busca do cliente), "Tags", "Comentários", "Atividade com recorrência" e "Criar um compromisso no seu Outlook". Salva em "Salvar"; fecha sem salvar no "×" do alto. Depois de salvar, procure na lista "Tarefas abertas".
- Novo compromisso: aba "Calendário", "Novo compromisso". Abre "Criar compromisso": "Assunto", "Data" e "Hora" de "Início" e de "Fim" e "Atribuído a" obrigatórios; "Local", "Compromisso Todo o Dia", "Repetir", "Tipo" ("Relacionamento", "Revisão de Carteira", "Revisão Anual", "Não se aplica a régua"), "Descrição", lembrete ("Tempo antes do compromisso", 15 minutos de padrão) e, em "Relativo ao Registro Salesforce", "Nome" (contato) e "Relativo a" (conta). Salva em "Salvar"; sai em "Cancelar". Depois de salvar, procure no calendário da semana.
- Nova oportunidade: aba "Oportunidades", "Criar". Abre "Criar oportunidade": "Tipo de oportunidade" ("Aportes", "Câmbio", "Consórcio", "Contratação de previdência", "Crédito", "DCM", "Estruturadas", "Internacional", "Outros", "Portabilidade de previdência", "Real Estate", "Resgate", "Seguros", "STVM"), "Valor mapeado", "Conta financeira" (busca do cliente), "Data prevista para o fechamento" (só depois de hoje), "Probabilidade de fechamento" ("Frio", "Morno", "Quente"), "Fase" (travada), "Atribuir à", "Tags", "Descrição". Nenhum campo marcado como obrigatório. Salva em "Salvar"; sai em "Cancelar". Depois de salvar, procure na lista "Minhas Oportunidades abertas".
- Novo lead: aba "Leads", "Criar". Abre "Nova indicação de Lead": "Primeiro nome", "Sobrenome", "CPF", "Email", "Celular", "Patrimônio estimado", "Empresa", "Origem" ("Eventos", "Família e Amigos", "Indicação de Cliente", "Indicação de funcionário", "Indicação de Lead", "Lista Fria", "Outros", "Simulador", "Web"), "Indicado por", "Atribuir à", "Endereço" (recolhido) e "Descrição". Salva em "Criar"; sai em "Cancelar". Depois de salvar, procure na lista "Meus Leads abertos".

Permitido: as abas da barra do app; o seletor de lista ao lado do título; "Fechar" nos avisos; nas ações acima, o botão que abre o formulário, os campos que o pedido preenche, o botão de salvar que cada uma nomeia, "Cancelar" e "×".

Proibido: o nome do cliente ou do lead numa linha ou card (abre a página dele; cliente só pela tela `Busca de cliente`); "Novas Tarefas" e "Criar Oportunidades", em "Contas" (pedem marcar clientes na lista; use as ações acima); "Gerenciar TAGs"; "Alterar proprietário" e "Alterar status: Perdido", em "Leads" (liberados pelo dono, mas pedem marcar leads na lista e não foram conferidos); o "+" do topo, que cria registro; o ícone "Arrastar e soltar" de um compromisso no "Calendário"; o lápis de editar nas células; "Salvar como" e "Adicionar ao painel", no menu do relatório; "Lembre-me mais tarde" e "Não desejo registrar meu celular".

## Prioridades do CRM

Clientes do assessor com atividade a tratar, um card por cliente, com o motivo, o prazo, o NET e o saldo.

- URL: `https://assessorxp.lightning.force.com/lightning/n/Tela_de_Prioridades`. Pela tela `CRM`, aba "Tela de Prioridades" na barra do app. Com o CRM já aberto no navegador, a URL abre direto; se cair em login ou em "Registre seu celular", vale a regra da tela de login.
- Conferida em: 02/12/2026.
- Trava: "Ver como", no alto à esquerda, diz de qual assessor é a lista. Abre no usuário logado, que é o assessor (provável: o mesmo nome vem em "Atribuir à" nos formulários), e usuário com acesso gerencial pode trocar para qualquer assessor do escritório. Confira que o nome em "Ver como" é o do assessor da configuração do bot. Se não for: clique no nome, digite o código do assessor em "Pesquise o assessor" e clique na linha que mostra esse código embaixo do nome (a troca em si não foi conferida). Sem o assessor na configuração, pergunte antes de ler ou gravar.
- Leitura: leia o texto da página inteira. Uma leitura que pega só o bloco principal da página devolve só o primeiro card. O número no botão de filtro ativo ("Todos clientes", "Atividades Críticas") é quantos cards esperar. No pé da lista, "Carregar mais itens" traz o resto; clique até aparecer "Não há mais itens".
- Botões de filtro no alto, cada um com um filtro próprio à direita:
  - "Todos clientes": todos os cards.
  - "Atividades Críticas": "Filtrar por atividade", com "Boas-vindas", "Liquidação Master", "Revisão anual", "Saldo em Conta" e "Todas atividades". Pela ajuda da tela, atividade crítica decorre de um evento ou gatilho objetivo e pede atuação rápida (exemplo dela: recebimento de TED). Com uma atividade escolhida, o card continua mostrando todas as atividades dele.
  - "Tarefas" ("Filtrar por período"), "Campanhas escritório", "Expert Allocation" e "Consultivas" ("Filtrar por campanha"), "Informações do cliente" ("Filtrar por informações do cliente") e o marcador (favoritos): estavam vazios na conferência ("Você não possui clientes com o filtro utilizado"), e as opções dos filtros vêm só com dado. Cards e opções desses não conferidos.
- "Ordenar por": "Criticidade" (o padrão, decrescente), "Net", "Saldo" (o "Saldo conta investimento" do card) e "Relacionamento", cada um crescente ou decrescente. Volte a "Criticidade" decrescente ao terminar.
- "Pesquisar cliente": pela ajuda da tela, acha por código do assessor, número da conta, nome, CPF, e-mail ou tag. Não conferido.
- Card de cada cliente:
  - Etiquetas no alto: "Cliente crítico" e uma etiqueta de perfil ("Agressivo" e outros perfis, "DESATUALIZADO", "SEM PERFIL", "NÃO PREENCHIDO"; o que "DESATUALIZADO" desatualiza não foi conferido).
  - Campos "Conta" (nome do cliente), "Número da conta", "PLD", "Telefone", "NET", "E-mail", "Saldo conta investimento". Números em reais no formato `R$ 1.234,56`.
  - O "ⓘ" ao lado de "NET" e de "Saldo conta investimento" mostra, ao passar o mouse, "Atualizado: DD/MM/AAAA": é a data do número, e o bot a cita junto.
  - À direita, "Último relacionamento", "Última revisão de Carteira" e "Última revisão Anual", como "Há N dia(s)" ou "Sem atividades" quando não há.
- "Ver atividades", no pé do card, abre a tabela "Atividades críticas (N)": nome da atividade, "Atuar até" (DD/MM/AA) e "Valor". O texto da página traz também a "Descrição" de cada uma. Na de saldo parado ("Cliente com R$ ... parado na conta investimento"), a descrição traz o saldo dos últimos dias, com o aviso da tela de que tem defasagem de 1 dia, em formato americano (`R$ 1,234.00 (USD ...)`), e "Sugestões de alocação da liquidez" (fator de risco, produto recomendado, espaço disponível). O "Valor" e o número no nome da atividade podem diferir do "Saldo conta investimento" do card: cite cada número com o campo de onde veio.

Pedidos:

- Quem contatar hoje e por quê: "Atividades Críticas", ordem "Criticidade". Para cada card, nome, número da conta e as atividades com "Atuar até" e "Valor". Meio: tela.
- Clientes com saldo parado, revisão anual ou boas-vindas pendente: "Atividades Críticas" e a atividade em "Filtrar por atividade". Saldo: o "Saldo conta investimento" do card, com a data do "ⓘ". Meio: tela.
- Maiores saldos ou NET da lista: "Todos clientes" e "Ordenar por" "Saldo" ou "Net" decrescente. Cobre só os clientes da lista; para a carteira inteira, a tela `Relatórios operacionais`. Meio: tela.
- NET, saldo, último relacionamento e revisões de um cliente que está na lista: o card dele, achado pelo "Número da conta". Cliente fora da lista: tela `Relatórios operacionais`. Meio: tela.

Ações (formulário aberto e cancelado na conferência; nada foi salvo, e onde o registro aparece depois é suposição). Meio: ação.

- Registrar relacionamento: "Registrar relacionamento", no card do cliente pedido. Abre "Registrar Relacionamento - <nome> - <número da conta>": confira que o número do título é a conta pedida antes de preencher.
  - Campos do alto: "Assunto", "Canal de engajamento" ("Whatsapp", "Ligação", "Email", "Reunião presencial", "Video chamada"), "Data do relacionamento" (hoje de padrão), "Tipo do relacionamento" ("Relacionamento", "Revisão de Carteira", "Revisão Anual", "Não se aplica a régua") e "Detalhes".
  - Tabela das atividades críticas do cliente, com "Tema abordado?" em cada uma: "Sim", "Não" ou "Reagendar" (pelo texto da página, "Reagendar" pede "Nova data", obrigatória; não clicado). Marque só o que o assessor disse de cada atividade.
  - Seções recolhidas, abertas só quando o pedido traz o dado: "Nova oportunidade" (os campos de "Criar oportunidade" da tela `CRM`, com "Conta financeira" já preenchida com o cliente; o "+" acrescenta outra), "Nova tarefa e compromisso" ("Adicionar tarefa": "Assunto", "Atribuir à", "Tags", "Data da tarefa", "Comentários", "Atividade com recorrência", "Criar um compromisso no seu Outlook") e "Novo Lead (Referral)" (os campos de "Nova indicação de Lead", com "Indicação de Cliente" em "Origem").
  - Salva em "Registrar relacionamento", no pé; sai em "Cancelar" ou no "×". Depois de salvar, procure o "Último relacionamento" do card (o card pode sair da lista).
- "Não consegui contato": não conferido; o clique pode já gravar. A confirmação da regra de gravação vem antes do clique. Se abrir um formulário, o bot sai sem salvar (os campos não estão mapeados) e avisa o assessor. Resultado: `salvo, não confirmado`, porque nenhum campo conferido muda.

Permitido: os botões de filtro do alto; "Filtrar por atividade" e os outros filtros à direita; "Ordenar por"; "Carregar mais itens"; "Ver atividades"; o ícone de atualizar, ao lado de "Ordenar por"; passar o mouse no "ⓘ"; "Ver como" e "Pesquise o assessor", só para ir ao assessor da configuração; nas ações acima, o botão que abre o formulário, os campos que o pedido preenche, "Sim", "Não" e "Reagendar" de cada atividade, "Registrar relacionamento" do pé, "Cancelar" e "×".

Proibido: o marcador à esquerda das etiquetas de cada card ("Favoritar", grava); o nome do cliente e o número da conta, que são links para a página dele; a seta à esquerda de cada atividade (não conferida; a descrição já está no texto).
