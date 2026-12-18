# Os números mudam de um slide para o outro

**De:** Teresa, diretora de Operações

> Na apresentação de vocês, a **receita total** do slide 3 não bate com a do
> slide 7, e o **número de pedidos** está diferente do relatório. Isso derruba a
> confiança na recomendação inteira. Preciso de **uma fonte só**, com os três
> números oficiais certos: receita total, número de pedidos e ticket médio. O
> script é o `chamados/s2.py`.

**Está resolvido quando:** `chamados.numeros_oficiais` traz, da mesma fonte (`analytics.pedidos`, sem filtros escondidos), a `receita_total`, o número de `pedidos` e o `ticket_medio`, todos corretos e coerentes entre si.

## Como resolver

1. Rode: `make rodar f=chamados/s2.py`. Cada número sai de uma consulta com um filtro diferente.
2. A receita exclui devolvidos; o "pedidos" conta clientes; o ticket usa só cupom. Três fontes, três filtros — não batem.
3. Calcule os três da **mesma** base, sem filtro, rode de novo e confira: `make conferir c=s2`

Não mexa nos pedidos: o problema é cada métrica sair de uma conta diferente.
