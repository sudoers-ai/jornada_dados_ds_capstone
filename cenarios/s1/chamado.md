# A diretoria não vê a margem da estimativa

**De:** Teresa, diretora de Operações

> Vocês me trouxeram o ticket médio dos **clientes de primeira compra no RJ que
> usaram cupom** como um número exato, e a partir dele querem redirecionar o
> orçamento de cupom. Mas são **poucos pedidos**. Qual é a **margem**? Sem a
> faixa, eu não decido. O script é o `chamados/s1.py`.

**Está resolvido quando:** `chamados.estimativa_ticket` traz o ticket médio do segmento **e** o intervalo de confiança de 95% (inferior e superior), com a faixa realmente abrindo em torno do ponto, além do `n` de pedidos.

## Como resolver

1. Rode: `make rodar f=chamados/s1.py`. Hoje o inferior e o superior são iguais ao ponto: faixa zero.
2. Calcule o IC 95%: média ± 1,96 × erro padrão (desvio padrão amostral ÷ raiz de n).
3. Corrija, rode de novo e confira: `make conferir c=s1`

Com poucos pedidos, a faixa é mais larga — e é isso que a diretoria precisa ver antes de mexer no orçamento.
