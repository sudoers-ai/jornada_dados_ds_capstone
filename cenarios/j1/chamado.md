# O ticket médio do app está absurdo

**De:** Marina, do Marketing

> O relatório diz que o **ticket médio do app passa de R$ 100 mil**, e isso não
> faz sentido: a maioria dos pedidos é bem menor. Desconfio que a conta está
> dividindo errado. O script que monta a tabela é o `chamados/j1.py`. Pode
> deixar o ticket médio **honesto**, por canal?

**Está resolvido quando:** `chamados.ticket_por_canal` tem, para cada canal, o número de pedidos e o ticket médio de verdade (a receita dividida pelo número de **pedidos**).

## Como resolver

1. Rode e veja o número inflado: `make rodar f=chamados/j1.py`
2. Olhe a conta do ticket: ela divide a receita pelo número de **clientes**, não de **pedidos**. Como cada cliente compra várias vezes, o valor explode.
3. Corrija o `chamados/j1.py`, rode de novo e confira: `make conferir c=j1`

Não mexa nos pedidos: eles estão certos. O que está errado é a conta do ticket.
