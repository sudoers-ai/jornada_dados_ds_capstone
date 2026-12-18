# "A receita despencou no último mês" — despencou mesmo?

**De:** Marina, do Marketing

> Fui montar o gráfico de receita mês a mês e o **último mês caiu quase a zero**.
> Entrei em pânico, mas aí percebi que a base talvez não tenha o mês inteiro. Se
> for isso, não é queda nenhuma — é só mês incompleto. Preciso da receita mensal
> com uma marca de **quais meses estão completos**, para eu não anunciar uma
> queda que não existe. O script é o `chamados/p3.py`.

**Está resolvido quando:** `chamados.receita_mensal` tem a receita de cada mês e uma coluna `completo` que marca como **false** os meses parciais (o primeiro, que começa no meio, e o último, que tem poucos dias).

## Como resolver

1. Rode e olhe o último mês: `make rodar f=chamados/p3.py`. Ele marca todos os meses como completos.
2. Veja o primeiro e o último dia dos dados (`min(dt_pedido)` e `max(dt_pedido)`). O primeiro mês não começa no dia 1; o último não vai até o fim.
3. Marque `completo=false` nesses meses parciais, rode de novo e confira: `make conferir c=p3`

Não mexa nos pedidos: a receita baixa dos meses das pontas é real — o erro é lê-la como queda.
