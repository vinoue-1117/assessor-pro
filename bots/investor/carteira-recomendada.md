# Carteira recomendada e ativos foco: formato

A carteira recomendada e os ativos foco do escritório ficam numa skill própria do Investor, `investor-carteira-recomendada`, que o dono grava e mantém no bot de time. O conteúdo real não entra neste repositório ([ADR 0002](../../docs/adr/0002-carteira-recomendada-e-ativos-foco-ficam-fora-do-repositorio.md)). Aqui ficam o formato, o exemplo [`carteira-recomendada-exemplo.md`](carteira-recomendada-exemplo.md), com valores fictícios, e o validador [`scripts/conferir.py`](scripts/conferir.py).

A skill não entra na `## Skills` do [`bot.md`](bot.md), porque não é ponteiro, e não traz o endereço deste repositório: a instalação não toca nela.

## Conferir

```
python scripts/conferir.py <arquivo>
```

A saída é `ok`, ou uma linha por erro com exit code diferente de zero. O dono roda antes de gravar a skill no bot. O bot roda a cada uso, pela `investor-core`, e não usa o conteúdo que não dá `ok`.

## Arquivo

O frontmatter (`name` e `description`) e o texto antes da primeira seção são livres. Depois vêm quatro seções `## `, com estes nomes:

| Seção | Forma |
| --- | --- |
| `cabecalho` | linhas `- campo: valor` |
| `carteira_recomendada` | tabela markdown |
| `ativos_foco` | uma subseção `### <codigo>` por ativo foco, com linhas `- campo: valor` |
| `parametros_recomendacao` | tabela markdown |

O ativo foco não é linha de tabela porque a `tese` e a `observacao` são texto longo, e célula de tabela não aceita `|`. Cada campo fica numa linha só. Campo opcional vazio pode ficar de fora. O validador recusa coluna, campo e seção que não conhece.

Percentual é número de 0 a 100, com vírgula ou ponto decimal. Data é `DD/MM/AAAA`.

## cabecalho

| Campo | Regra |
| --- | --- |
| `mes_referencia` | `MM/AAAA`; vale para o arquivo inteiro |
| `revisao` | inteiro ≥ 1; sobe quando o dono corrige o arquivo no mesmo mês |

## carteira_recomendada

Colunas `perfil`, `fator_de_risco`, `minimo_pct`, `recomendado_pct` e `maximo_pct`, com uma linha para cada perfil e fator de risco.

- `perfil`: Conservador, Moderado, Agressivo.
- `fator_de_risco`: Pós-Fixado, Pré-Fixado, Inflação, Multimercados, Alternativos, Fundos Listados, Renda Variável, Renda Fixa Global, Renda Variável Global. Os 9 em todo perfil.
- Em cada linha, `minimo_pct ≤ recomendado_pct ≤ maximo_pct`.
- Por perfil, a soma de `recomendado_pct` é 100. Com a ordem da faixa, a soma dos mínimos não passa de 100 e a dos máximos não fica abaixo.

Na transcrição do PDF "Carteiras de Alocação" da XP, a Sofisticada entra como Agressivo.

## ativos_foco

O `### <codigo>` é a chave do ativo foco: texto curto escolhido pelo dono, estável entre meses e único no arquivo. A oferta em reserva entra só com o `codigo` e ganha o `codigo_cetip` numa revisão, quando ele existir.

| Campo | Obrigatório | Regra |
| --- | --- | --- |
| `nome` | sim | texto |
| `fator_de_risco` | sim | um dos 9 da carteira recomendada; é o do dono, mesmo quando outra fonte diz outro |
| `produto_n1` | sim | Renda Fixa, Fundos, Renda Variável, COE, Previdência |
| `produto_n2` | sim | Renda Fixa: Emissão Bancária, Crédito Privado, Título Público. Fundos: Abertos, Cetipado, Alternativos, Renda+, Listado. Renda Variável: Ações, Estruturados. COE: COE. Previdência: Previdência |
| `produto_n3` | não | Fundos: Renda Fixa, Multimercado, Ações, Cambial, FII, FIDC, FIP, FIAGRO. Renda Fixa: CDB, LCA, LCI, LCD, LF, LIG, Debênture, CRI, CRA, CPR, NTN-B, NTN-F, LTN, LFT. Nos outros, vazio |
| `mercado` | não | `oferta` ou `secundario`; vazio quando não se aplica (fundo aberto, Tesouro Direto) |
| `publico_alvo` | sim | Geral, Qualificado, Profissional |
| `cnpj` | não | 14 dígitos, sem pontuação |
| `codigo_cetip` | não | letras maiúsculas e dígitos |
| `codigo_selic` | não | dígitos; com `data_vencimento`, separa os vencimentos do mesmo título |
| `ticker` | não | ticker B3, em letras maiúsculas e dígitos |
| `isin` | não | 2 letras, 9 letras ou dígitos e 1 dígito |
| `data_vencimento` | não | `DD/MM/AAAA` |
| `data_encerramento` | com `mercado: oferta` | `DD/MM/AAAA`; último dia em que o cliente consegue reservar ou comprar |
| `prioridade` | não | inteiro ≥ 1; ordem dentro do fator, 1 primeiro |
| `tese` | sim | por que é foco, com os riscos |
| `observacao` | não | condição da oferta, taxa teto e o resto |

Não há campo de taxa nem de preço. Número escrito na `tese` ou na `observacao` é dado do escritório naquele mês, não taxa de mercado atual.

## parametros_recomendacao

Colunas `chave`, `valor` e `descricao`. A única chave é `limite_por_ativo_pct`, obrigatória: máximo num ativo, em % do patrimônio total do cliente.

## Coluna nova

Coluna nova entra opcional (vazia é nula), neste formato e no validador no mesmo diff. Tipo novo de produto é um valor novo nas listas de `produto_n1`, `produto_n2` e `produto_n3`, não uma seção nova.
