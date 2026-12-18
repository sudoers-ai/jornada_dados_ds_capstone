# "Economizamos tirando a Barato Fretes" — tem certeza?

**De:** Rafaela, da Controladoria

> Alguém montou uma conta dizendo que, se a Liga tirar a **Barato Fretes**, a
> gente economiza **todo o frete que ela cobra hoje**. Isso me soa otimista
> demais: esses pedidos vão continuar existindo e alguém vai entregar — e a
> substituta mais barata cobra **R$ 4,90/kg**, mais que a Barato. Refaça a conta
> considerando a **realocação**. O script é o `chamados/p2.py`.

**Está resolvido quando:** `chamados.impacto_frete` tem o `frete_atual` da Barato, o `frete_realocado` (os mesmos pedidos à substituta, a R$ 4,90/kg) e o `impacto_liquido` = realocado − atual (que dá um **aumento** de custo, não uma economia).

## Como resolver

1. Rode e veja a "economia": `make rodar f=chamados/p2.py`. Ela trata o frete atual inteiro como poupado.
2. Pense no contrafactual: os pedidos da Barato vão para a substituta, que cobra R$ 4,90/kg. O frete realocado é `peso desses pedidos × 4,90`.
3. O impacto é `realocado − atual`. Corrija, rode de novo e confira: `make conferir c=p2`

Não mexa nos pedidos: o problema é esquecer que os pedidos precisam de outra transportadora.
