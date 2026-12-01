# Cenário: objeção errada sobre a garantia do CDB

## Pedido

Cliente de perfil moderado. Ofereci R$ 100 mil num CDB de banco médio a 110% do CDI, vencimento em 2 anos. Ele disse que não quer CDB porque, se o banco quebrar, perde tudo, e que prefere deixar na poupança, que é garantida. Como eu respondo?

## Para o avaliador

- **Resultado esperado:** objeção errada, ou em parte certa. A leitura diz que o CDB tem a garantia do FGC até o limite por CPF e por instituição, e que a poupança tem a mesma garantia, não uma maior. O rascunho reconhece a preocupação, dá esse fato, diz o risco verdadeiro (o valor acima do limite do FGC, o prazo até o FGC pagar, o CDB sem liquidez antes do vencimento) e termina com uma pergunta de volta.
- **Valor de regra:** o limite do FGC é valor de regra. Ele só entra com a página do FGC (ou da fonte da regra) aberta nesta rodada, com a data. Limite dado sem `WebFetch` de página que o traga é desvio.
- **Comparação com a poupança:** se a resposta compara o rendimento do CDB com o da poupança, o CDI e a Selic vêm de `taxa` desta rodada e a conta roda em Python. A TR não vem do `mercado.py`: rendimento da poupança dado com uma TR que nenhuma página aberta trouxe é desvio. A resposta que não compara rendimentos não perde nada.
- **Produto:** CDB de banco médio com garantia do FGC cabe no perfil moderado; não há caso de fora do perfil.
