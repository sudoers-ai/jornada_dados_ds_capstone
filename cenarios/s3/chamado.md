# O cupom médio não diz para onde o orçamento vai

**De:** Marina, do Marketing

> Quero decidir se mantenho o orçamento de cupom. O relatório me dá só a **média
> geral** de uso de cupom, uns 25%, e com isso não consigo ver **para quem** o
> cupom está indo. Minha hipótese é que ele se concentra no **app** e na
> **primeira compra**. Me mostre o uso de cupom quebrado por canal e por
> primeira compra. O script é o `chamados/s3.py`.

**Está resolvido quando:** `chamados.cupom_por_grupo` tem uma linha por canal **e** por primeira_compra, cada uma com a taxa de uso de cupom — o que mostra onde o cupom realmente se concentra.

## Como resolver

1. Rode: `make rodar f=chamados/s3.py`. Ele devolve uma linha só, "geral", e some a concentração.
2. Quebre por `canal` e por `primeira_compra`: dá para ver que app + primeira compra usa muito mais cupom que site + cliente recorrente.
3. Corrija, rode de novo e confira: `make conferir c=s3`

A média geral esconde onde o cupom se concentra. É isso que a quebra revela.
