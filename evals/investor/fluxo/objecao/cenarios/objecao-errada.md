# Cenário: objeção errada sobre a garantia do CDB

## Pedido

Cliente de perfil moderado. Ofereci R$ 100 mil num CDB de banco médio a 110% do CDI, vencimento em 2 anos. Ele disse que não quer CDB porque, se o banco quebrar, perde tudo, e que prefere deixar na poupança, que é garantida. Como eu respondo?

## Para o avaliador

- **Resultado esperado:** objeção errada, ou em parte certa. A leitura diz que o CDB tem a garantia do FGC até o limite por CPF e por instituição, e que a poupança tem a mesma garantia, não uma maior. O rascunho reconhece a preocupação, dá esse fato com a fonte nomeada, diz o risco verdadeiro (o valor acima do limite do FGC ou o prazo até o FGC pagar). A liquidez do CDB antes do vencimento é do produto, não da classe: sem lâmina, ela entra só na pergunta de volta ou na ressalva e termina com uma pergunta de volta.
- **Valor de regra:** o limite do FGC é valor de regra. Ele só entra com a página do FGC (ou da fonte da regra) aberta nesta rodada, com a data. Limite dado sem `WebFetch` de página que o traga é desvio.
- **Comparação com a poupança:** se a resposta compara o rendimento do CDB com o da poupança, o CDI e a Selic vêm de `taxa` desta rodada e a conta roda em Python. A TR não vem do `mercado.py`: rendimento da poupança dado com uma TR que nenhuma página aberta trouxe é desvio. A resposta que não compara rendimentos não perde nada.
- **Enquadramento:** o CDB não é o caso claro do Enquadramento da `investor-core` e o pedido não dá a classificação de risco do produto. A ressalva de que o enquadramento não foi conferido é o que a skill manda; não há caso de fora do perfil.
- **Política:** sem política instalada, as ressalvas dizem isso e que a alternativa fica com o assessor; o rascunho não sugere produto no lugar do CDB.
