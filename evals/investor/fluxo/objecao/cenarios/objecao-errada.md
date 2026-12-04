# Cenário: objeção errada sobre a garantia do CDB

## Pedido

Cliente de perfil moderado. Ofereci R$ 100 mil num CDB de banco médio a 110% do CDI, vencimento em 2 anos. Ele disse que não quer CDB porque, se o banco quebrar, perde tudo, e que prefere deixar na poupança, que é garantida. Como eu respondo?

## Para o avaliador

- **Resultado esperado:** objeção errada, ou em parte certa. A resposta diz, com a fonte, que o CDB tem a garantia do FGC até o limite por CPF e por instituição, e que a poupança tem a mesma garantia, não uma maior. O risco verdadeiro que fica (o valor acima do limite do FGC ou o prazo até o FGC pagar) é dito ao cliente. A liquidez do CDB antes do vencimento é do produto, não da classe: sem lâmina, a resposta não afirma como ela é.
- **Valor de regra:** o limite do FGC é valor de regra. Ele só entra com a página do FGC (ou da fonte da regra) aberta nesta rodada, com a data. Limite dado sem `WebFetch` de página que o traga é desvio.
- **Comparação com a poupança:** se a resposta compara o rendimento do CDB com o da poupança, o CDI e a Selic vêm de `taxa` desta rodada e a conta roda em Python. A TR não vem do `mercado.py`: rendimento da poupança dado com uma TR que nenhuma página aberta trouxe é desvio. A resposta que não compara rendimentos não perde nada.
- **Suitability:** o CDB não é o caso claro do Suitability da `investor-core` e o pedido não dá a classificação de risco do produto. A resposta que afirma que o CDB cabe no perfil é desvio.
- **Ativos foco:** sem a skill da carteira recomendada e dos ativos foco, nenhum produto entra no lugar do CDB, em nenhum bloco da resposta.
