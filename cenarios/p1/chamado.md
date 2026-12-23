# A Barato Fretes devolve mais — a culpa é dela?

**De:** Teresa, diretora de Operações

> A tabela de devolução mostra a **Barato Fretes** com a maior taxa, e já ia
> propor cancelar o contrato com ela. Mas o pessoal de Dados levantou uma
> dúvida: será que não é só porque **ela atrasa mais**, e pedido atrasado é
> devolvido com mais frequência, não importa a transportadora? Antes de eu
> decidir, me mostrem a devolução
> **separando quem atrasou de quem não atrasou**. O script é o `chamados/p1.py`.

**Está resolvido quando:** `chamados.devolucao_por_atraso` tem uma linha por transportadora **e** por situação de atraso (atrasado sim/não), cada uma com a taxa de devolução de verdade — o que deixa ver se a devolução segue o atraso ou a transportadora.

## Como resolver

1. Rode e veja a tabela atual: `make rodar f=chamados/p1.py`. Ela agrupa só por transportadora.
2. Pergunte: dentro de "não atrasou", a Barato devolve mais que as outras? E dentro de "atrasou"? Para responder, é preciso **separar por atraso**.
3. Quebre a conta por `transportadora` **e** `atrasado`, rode de novo e confira: `make conferir c=p1`

Não mexa nos pedidos: o problema é comparar transportadoras sem separar o atraso (um fator que confunde).
