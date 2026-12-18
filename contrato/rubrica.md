# ⚖️ A rubrica da banca

> ⬅️ [O contrato](./README.md) · [README principal](../README.md)

O `make conferir` garante que a entrega está **completa e reprodutível**. A
**nota** é da banca, e mede a **qualidade** — o que a conferência não julga.

A entrega só vai à banca com o **`make conferir` verde**. Uma entrega que não
passa na conferência não é avaliada (está incompleta).

## Os critérios e os pesos

| # | Critério | Peso | O que a banca olha |
|---|---|---|---|
| 1 | **Problema e indicador** | 20% | a decisão é real e relevante para a Liga; o indicador mede mesmo a decisão; escopo, hipóteses e critérios de sucesso estão claros |
| 2 | **Dados, análise e baseline** | 20% | a preparação e a análise exploratória sustentam o caso; o baseline é honesto e bem calculado |
| 3 | **Método e avaliação** | 20% | o método responde à decisão; a avaliação usa a régua certa; a discussão de causalidade é cuidadosa (o efeito é atribuível à mudança?) |
| 4 | **Recomendação e impacto** | 20% | a recomendação é clara e defensável; o impacto é estimado com cenários; há plano de adoção e de acompanhamento |
| 5 | **Limitações, riscos e documentação** | 10% | limites dos dados e do método; vieses, riscos de modelo e privacidade; model card quando aplicável |
| 6 | **Apresentação e defesa** | 10% | narrativa executiva com evidência; clareza sobre a incerteza; resposta à **pergunta ao vivo** da banca |

## Os níveis (para cada critério)

| Nível | Descrição |
|---|---|
| **Excelente** | atende o critério e antecipa objeções; decisões justificadas com evidência |
| **Bom** | atende o critério, com lacunas pequenas |
| **Suficiente** | atende o mínimo; faltam cuidado ou profundidade |
| **Insuficiente** | não atende o critério |

## A pergunta ao vivo

Na defesa, a banca muda **uma premissa** do caso (um custo, um volume, uma
restrição) e pede como a recomendação mudaria. Mede se a equipe entende o
próprio método e os seus limites, e não só o resultado.

## Observação sobre o uso de IA

Se a equipe usar um componente de IA (um modelo de linguagem para resumir ou
classificar texto, por exemplo), ele entra no **model card** e nas
**limitações/riscos**: o que o modelo faz, onde erra, e por que a decisão não
depende cegamente dele. A conferência não exige IA; a banca avalia o uso quando
houver.
