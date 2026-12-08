---
name: investor-renda-fixa
description: 'Sugestão de título ou fundo de renda fixa para aplicar um valor de um cliente, pela carteira recomendada e pelos ativos foco: siga quando o pedido for onde ou em que aplicar um valor de um cliente em renda fixa.'
---

# Investor — renda fixa para um valor do cliente

O assessor traz a conta de um cliente e um valor para aplicar. A resposta é uma sugestão, no chat, de títulos ou fundos de renda fixa: ativos foco que estão na prateleira, com o valor em R$ e o motivo de cada linha. O valor vai para os fatores de risco de renda fixa mais abaixo do recomendado na carteira recomendada do perfil do cliente. Quem decide e manda a ordem é o assessor.

As travas da `investor-core` valem aqui.

## Antes de começar

- Sem a conta ou sem o valor no pedido, pergunte o que falta.
- A sugestão depende da skill da carteira recomendada e dos ativos foco, conferida como a `investor-core` manda (Carteira recomendada e ativos foco). Sem ela, sem o `ok` do `conferir.py` ou sem o arquivo dela no Shell, diga isso numa linha e não sugira produto.

## Dados

- **Carteira do cliente:** perfil, base, Saldo em Conta e fator de cada posição saem como na `investor-carteira` (Dados), dos mesmos relatórios do Hub, pela `investor-hub`. As contas rodam em Python, e o código imprime cada número que a resposta usa.
- **Origem do valor:** dinheiro novo soma à base. Valor que sai do Saldo em Conta não muda a base e sai do Saldo em Conta. Sem a origem no pedido, conte como dinheiro novo e diga isso nos parâmetros. Com a origem no Saldo em Conta e o valor maior que ele, diga os dois números e pergunte.
- **Base depois:** todo percentual da sugestão e o limite por ativo são sobre a base depois da aplicação.
- **Público do cliente:** Qualificado ou Profissional só quando o pedido disser. Sem isso, o cliente é do público Geral.

## Para onde vai o valor

Os fatores desta skill são os de renda fixa local: Pós-Fixado, Pré-Fixado e Inflação. O fator de um ativo foco é o `fator_de_risco` dele, também quando ele é fundo.

- Recebem valor só os fatores que estão abaixo do `recomendado_pct` do perfil antes da aplicação, primeiro o mais abaixo. Fator no recomendado ou acima não recebe.
- O recomendado decide só quem recebe. O teto de cada fator é o `maximo_pct`: o fator que recebe pode passar do recomendado, e nenhum passa do máximo depois da aplicação.
- O valor é alocado até onde essas regras e as da seleção, abaixo, deixam. O que sobra é resíduo.
- Fator fora da renda fixa abaixo do recomendado aparece nas ressalvas, com o percentual e a faixa, sem valor: o produto dele não é desta skill.
- O assessor pode trocar na conversa o recomendado de um fator ou o limite por ativo. Vale o valor dele, com o recomendado e a faixa ao lado, como a `investor-core` diz (Valor do assessor).

## Prateleira e seleção

- O produto sai dos ativos foco do fator, em ordem de `prioridade`, com as regras da `investor-core`: Suitability, `data_encerramento` e `publico_alvo` contra o público do cliente. Produto da prateleira que não é ativo foco não entra.
- O ativo foco entra só se está à venda na prateleira. A tela de cada tipo de produto e o meio de ler cada uma estão no mapa do Hub, pela `investor-hub`; leia a seção inteira de cada tela que usar, porque ela diz o formato do arquivo: títulos na tela `Prateleira de renda fixa`, na aba do tipo, e fundos cetipados na tela `Prateleira do secundário`. Ativo foco que a prateleira não mostra à venda, ou cuja tela o mapa não cobre, fica fora, com o motivo. Quando a prateleira traz o público do produto, vale o mais restrito entre ele e o `publico_alvo`.
- **Limite por ativo:** a posição que o cliente já tem no mesmo ativo mais o valor sugerido não passa de `limite_por_ativo_pct` da base depois. O Saldo em Conta não é ativo.
- **Estoque:** quando a prateleira traz o estoque e o preço, o valor da linha não passa do estoque vezes o preço. Sem eles, o estoque não limita o valor.
- **Resíduo:** o que não cabe nessas regras não vai para outro produto. A resposta diz quanto ficou de fora e por quê.
- A sugestão é em R$, sem taxa nem preço. Quantidade e aplicação mínima ficam com o assessor na ordem.

## Conferência

Antes de responder, grave a sugestão num JSON em `/tmp/investor-*` e rode `python3 /workspace/investor/conferir.py sugestao <arquivo da skill> <JSON>`. O `conferir.py` é o mesmo da conferência da skill.

```json
{"perfil": "Moderado", "publico": "Geral", "valor": 100000, "base": 500000,
 "linhas": [{"codigo": "<codigo do ativo foco>", "valor": 20000, "posicao": 30000}]}
```

`valor` é o valor do pedido, `base` é a base depois e `posicao` é o que o cliente já tem no ativo (0 se nada). Cada `erro:` é uma trava quebrada: tire ou reduza a linha, refaça a conta e rode de novo. Só sai a sugestão que deu `ok`. Cada `aviso:` vai para as ressalvas. A faixa da carteira recomendada não está no script: ela mede a lacuna e não trava a sugestão.

## Resposta

No chat, nesta ordem:

1. **Parâmetros:** perfil, público e de onde veio, valor e origem, base depois, limite por ativo em % e em R$, data do Diversificação e `carteira recomendada de MM/AAAA`.
2. **Fatores de renda fixa:** para Pós-Fixado, Pré-Fixado e Inflação, o percentual atual, o mínimo, o recomendado, o máximo e o percentual depois da sugestão.
3. **Sugestão:** uma linha por ativo foco, com o nome, o fator, o valor sugerido em R$ e em percentual da base depois, e o motivo. Ativo foco Qualificado ou Profissional sai com o público-alvo ao lado.
4. **Resíduo:** quanto ficou sem alocar e por quê. Sem resíduo, diga que o valor foi todo alocado.
5. **Ressalvas:** os avisos do `conferir.py`, os ativos foco que ficaram fora e o motivo de cada um, e os fatores fora da renda fixa abaixo do recomendado.

A resposta não traz dado de outra conta. Todo arquivo da tarefa (os do Hub, inclusive os da prateleira, o script com a conta e o JSON) fica só em `/tmp/investor-*` e é apagado no fim, junto com o que o navegador deixou na pasta de downloads.
