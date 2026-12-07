---
name: discurso-mensal
description: 'Monta o discurso macro do mês (discurso/discurso-macro.md, bloco "Cenário do mês" da mensagem de WhatsApp) a partir do PDF mensal de alocação da XP ("Carteiras de Alocação" ou "Relatório Mensal de Alocação"). Trigger: PDF de Carteiras de Alocação ou de Relatório Mensal de Alocação anexado, "montar o discurso/cenário do mês", "atualizar discurso macro".'
---

# Discurso mensal

Condensa o PDF mensal de alocação da XP no bloco "Cenário do mês" que o `assessor.py` coloca, igual para todos os clientes, no fim da mensagem de WhatsApp. Uso exclusivo de Victor neste repo; não é distribuída aos assessores.

## Fonte
Só o PDF fornecido na conversa. A XP publica o conteúdo em dois formatos, e as páginas que importam mudam de nome:

| Conteúdo | PDF "Carteiras de Alocação" | PDF "Relatório Mensal de Alocação" |
|---|---|---|
| Leitura de Brasil e mundo | Carta do CIO | Cenário Macroeconômico, a começar pelo quadro "Resumo" |
| Visão por classe | Perspectivas por Classe de Ativo | Perspectivas por Classe de Ativo e Posicionamento por Classe de Ativo |
| Mudanças na carteira | Carteiras de Alocação Brasil: o parágrafo de abertura ("Neste mês…") e a tabela "Mudanças realizadas por política" | Carteiras de Alocação Brasil: o quadro de texto acima da tabela de pesos |

O "Relatório Mensal de Alocação" não tem tabela de mudanças. Mudança por perfil só entra se o quadro de texto a descrever; não compare a tabela de pesos com a do mês anterior.

Glossário e disclaimers ficam de fora. Nada de conhecimento geral, notícia ou dado de mês anterior: se o PDF não diz, o texto não diz.

## Formato
Três blocos, nesta ordem, separados por uma linha em branco:

```
<!-- referência: MM/YYYY | fonte: <nome do arquivo PDF> -->
🇧🇷 *Brasil:* <1 ou 2 frases curtas>

🌐 *Mundo:* <1 ou 2 frases curtas>

🧭 *Carteira recomendada:* <1 ou 2 frases curtas>
```

- `MM/YYYY` é o mês do relatório de performance que vai junto (em geral, o mês anterior ao da capa do PDF).
- O total, sem a linha de comentário, tem teto de 550 caracteres, sem exceção: a mensagem inteira do cliente (números mais discurso) precisa caber nos 1.024 caracteres que o WhatsApp aceita na legenda de um anexo. O `assessor.py` aplica o mesmo teto (`TETO_DISCURSO`, contado com `len`) e recusa o lote se o discurso passar.
- Negrito do WhatsApp é `*texto*`. Sem `#` no início de linha de conteúdo: o script ignora essas linhas.

## Regras de conteúdo
- **Números**: evite. Todo número que entrar precisa aparecer literalmente no PDF. A mensagem já traz os números do cliente.
- **Sem recomendação de ativo**: nada de ativo, fundo, emissor ou ticker. Só classes (pós-fixado, inflação, prefixado, bolsa Brasil, bolsa internacional, fundos listados…).
- **Carteira recomendada** fala da carteira de alocação da XP, nunca da carteira do cliente. Mudança que não vale para os três perfis (Conservadora, Moderada, Sofisticada) não entra como geral: ou diz em quais perfis, ou fica de fora.
- Tom para pessoa física: frases diretas, sem jargão (`duration` → "vencimentos mais curtos"; `carrego` → "rendimento"; `overweight` → "mais peso"). Sem promessa de retorno.

## Passos
1. Leia as páginas da seção Fonte (Read com `pages`).
2. Redija os três blocos.
3. Conte os caracteres (`python -c` sobre o rascunho) e confira os limites. Total acima de 550: encurte antes de mostrar.
4. Mostre a Victor, numa só mensagem:
   - o rascunho;
   - a contagem por bloco e total;
   - cada afirmação com a página do PDF que a sustenta;
   - o que ficou de fora e por quê (ex.: mudança que não vale para todos os perfis).
5. Só com aprovação explícita: grave `discurso/discurso-macro.md` (UTF-8) com o texto aprovado, sem alterar nada, e rode `python scripts/check.py`.
6. Commit na `main` com a skill `commit`. A promoção `git push origin main:stable` só com "go" explícito de Victor: é ela que faz o texto chegar aos bots no próximo lote.
