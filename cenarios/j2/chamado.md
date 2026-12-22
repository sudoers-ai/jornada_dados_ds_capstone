# A soma por categoria não bate com o faturamento

**De:** Rafaela, da Controladoria

> Peguei a tabela de receita por categoria para conferir o fechamento, e a
> **soma geral ficou menor** que o nosso faturamento. Parece que
> **uma categoria sumiu** do relatório. O script é o `chamados/j2.py`. Pode trazer
> todas as categorias, com a receita certa?

**Está resolvido quando:** `chamados.receita_por_categoria` tem **todas** as categorias da Liga, cada uma com a receita de verdade, e a soma geral fecha com o faturamento total.

## Como resolver

1. Rode e conte as linhas: `make rodar f=chamados/j2.py`
2. Olhe a lista de categorias escrita à mão no script: falta uma. O `WHERE categoria IN (...)` corta exatamente a que ficou de fora.
3. Corrija (deixe o banco agrupar todas), rode de novo e confira: `make conferir c=j2`

Não mexa nos pedidos: o problema é a lista escrita à mão, que esquece uma categoria.
