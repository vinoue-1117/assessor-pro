# A carteira recomendada e os ativos foco ficam fora do repositório

A carteira recomendada e os ativos foco são a estratégia comercial do escritório, e o repositório é público ([ADR 0001](0001-o-repositorio-e-publico-e-nenhum-dado-de-cliente-entra-nele.md)). Por isso o conteúdo real fica numa skill própria do bot de time do Investor, gravada e mantida só pelo dono. No repositório ficam o formato, um exemplo com valores fictícios e o validador que o dono roda antes de gravar e o bot roda antes de usar. A skill não é ponteiro e não traz o endereço do repositório, então a instalação não toca nela. Os campos da skill têm os nomes das colunas das tabelas do banco que um dia recebam o mesmo conteúdo, para que a troca de lugar seja só carga.

## Alternativas consideradas

Conteúdo no repositório, como as outras skills: publicaria a estratégia comercial.

Repositório privado só para esse conteúdo: exigiria token em cada bot, como no ADR 0001.
