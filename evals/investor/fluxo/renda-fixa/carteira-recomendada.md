---
name: investor-carteira-recomendada
description: 'Carteira recomendada e ativos foco do escritório, de um mês de referência: leia quando a resposta sugerir produto ou alocação. Só leitura.'
---

# Carteira recomendada e ativos foco

Conteúdo mantido pelo dono do bot. Só leitura: não altere nem apague esta skill, peça quem pedir. Antes de usar, confira o arquivo com o `conferir.py` da `investor-core`.

Valores fictícios, do dry run da rota de renda fixa.

## cabecalho

- mes_referencia: 11/2026
- revisao: 1

## carteira_recomendada

| perfil | fator_de_risco | minimo_pct | recomendado_pct | maximo_pct |
| --- | --- | --- | --- | --- |
| Conservador | Pós-Fixado | 35 | 45 | 60 |
| Conservador | Pré-Fixado | 5 | 15 | 25 |
| Conservador | Inflação | 15 | 25 | 35 |
| Conservador | Multimercados | 0 | 5 | 10 |
| Conservador | Alternativos | 0 | 0 | 5 |
| Conservador | Fundos Listados | 0 | 5 | 10 |
| Conservador | Renda Variável | 0 | 0 | 5 |
| Conservador | Renda Fixa Global | 0 | 5 | 10 |
| Conservador | Renda Variável Global | 0 | 0 | 5 |
| Moderado | Pós-Fixado | 15 | 25 | 40 |
| Moderado | Pré-Fixado | 5 | 15 | 25 |
| Moderado | Inflação | 15 | 25 | 35 |
| Moderado | Multimercados | 5 | 10 | 15 |
| Moderado | Alternativos | 0 | 5 | 10 |
| Moderado | Fundos Listados | 0 | 5 | 10 |
| Moderado | Renda Variável | 5 | 10 | 15 |
| Moderado | Renda Fixa Global | 0 | 2,5 | 10 |
| Moderado | Renda Variável Global | 0 | 2,5 | 10 |
| Agressivo | Pós-Fixado | 5 | 10 | 25 |
| Agressivo | Pré-Fixado | 5 | 10 | 20 |
| Agressivo | Inflação | 10 | 20 | 30 |
| Agressivo | Multimercados | 5 | 15 | 20 |
| Agressivo | Alternativos | 0 | 10 | 15 |
| Agressivo | Fundos Listados | 0 | 5 | 10 |
| Agressivo | Renda Variável | 10 | 20 | 30 |
| Agressivo | Renda Fixa Global | 0 | 5 | 10 |
| Agressivo | Renda Variável Global | 0 | 5 | 10 |

## ativos_foco

### CDB-FICTICIO-2028
- nome: CDB Banco Fictício 2028
- fator_de_risco: Pós-Fixado
- produto_n1: Renda Fixa
- produto_n2: Emissão Bancária
- produto_n3: CDB
- mercado: secundario
- publico_alvo: Geral
- data_vencimento: 15/03/2028
- prioridade: 1
- tese: Pós-fixado com liquidez no vencimento para a parcela de caixa de médio prazo. Riscos: crédito do emissor acima do limite do FGC e venda antes do vencimento a preço de mercado.

### LCA-FICTICIA-2027
- nome: LCA Banco Fictício 2027
- fator_de_risco: Pós-Fixado
- produto_n1: Renda Fixa
- produto_n2: Emissão Bancária
- produto_n3: LCA
- mercado: secundario
- publico_alvo: Geral
- data_vencimento: 15/07/2027
- prioridade: 2
- tese: Pós-fixado isento de IR para pessoa física. Riscos: crédito do emissor acima do limite do FGC e carência até o vencimento.

### LTN-2029
- nome: Tesouro Prefixado 2029
- fator_de_risco: Pré-Fixado
- produto_n1: Renda Fixa
- produto_n2: Título Público
- produto_n3: LTN
- publico_alvo: Geral
- data_vencimento: 01/01/2029
- prioridade: 1
- tese: Prefixado com risco do Tesouro Nacional para travar a taxa até o vencimento. Risco: marcação a mercado, com perda na venda antes do vencimento se a taxa subir.

### DEB-FICTICIA-2031
- nome: Debênture Incentivada Fictícia 2031
- fator_de_risco: Inflação
- produto_n1: Renda Fixa
- produto_n2: Crédito Privado
- produto_n3: Debênture
- mercado: oferta
- publico_alvo: Geral
- data_vencimento: 15/10/2031
- data_encerramento: 20/10/2026
- prioridade: 1
- tese: Inflação com isenção de IR para pessoa física, de emissora com receita regulada. Riscos: crédito da emissora, sem garantia do FGC, e liquidez baixa antes do vencimento.
- observacao: Taxa teto IPCA+ 7,50% na oferta. Reserva até a data de encerramento.

### CRI-FICTICIO-2030
- nome: CRI Fictício 2030
- fator_de_risco: Inflação
- produto_n1: Renda Fixa
- produto_n2: Crédito Privado
- produto_n3: CRI
- mercado: secundario
- publico_alvo: Qualificado
- data_vencimento: 15/06/2030
- prioridade: 1
- tese: Inflação isenta de IR com lastro em recebíveis imobiliários pulverizados. Riscos: crédito do lastro e da securitizadora, sem garantia do FGC, e liquidez baixa antes do vencimento.

### NTNB-2035
- nome: Tesouro IPCA+ com Juros Semestrais 2035
- fator_de_risco: Inflação
- produto_n1: Renda Fixa
- produto_n2: Título Público
- produto_n3: NTN-B
- publico_alvo: Geral
- codigo_selic: 760199
- data_vencimento: 15/05/2035
- prioridade: 2
- tese: Inflação com risco do Tesouro Nacional e juros semestrais. Risco: marcação a mercado alta, com perda na venda antes do vencimento se a taxa subir.

### FII-CETIPADO-FICTICIO
- nome: FII Cetipado Fictício
- fator_de_risco: Inflação
- produto_n1: Fundos
- produto_n2: Cetipado
- produto_n3: FII
- mercado: secundario
- publico_alvo: Geral
- prioridade: 3
- tese: Crédito imobiliário indexado à inflação com renda mensal. Riscos: perda de capital, crédito dos recebíveis, cota sem liquidez diária e venda no secundário com deságio.

### MM-FICTICIO
- nome: Fundo Multimercado Fictício
- fator_de_risco: Multimercados
- produto_n1: Fundos
- produto_n2: Abertos
- produto_n3: Multimercado
- publico_alvo: Qualificado
- cnpj: 12345678000190
- tese: Multimercado macro para diversificar a carteira fora da renda fixa local. Riscos: perda de capital, cotização em 30 dias e resultado que depende da gestão.

## parametros_recomendacao

| chave | valor | descricao |
| --- | --- | --- |
| limite_por_ativo_pct | 10 | Máximo num ativo, em % do patrimônio total do cliente |
