# A taxa de atraso parece baixa demais

**De:** Teresa, diretora de Operações

> Preciso decidir se troco uma transportadora, e a tabela de atraso mostra
> **todas com taxa baixinha**, nenhuma passando de uns 15%. Isso não bate com as
> reclamações que recebo de uma delas. Acho que a conta da taxa está errada. O
> script é o `chamados/j3.py`. Pode deixar a taxa de atraso **por
> transportadora** correta?

**Está resolvido quando:** `chamados.atraso_por_transportadora` tem, para cada transportadora, o número de pedidos e a taxa de atraso de verdade (os atrasos **dela** divididos pelos pedidos **dela**).

## Como resolver

1. Rode e veja as taxas achatadas: `make rodar f=chamados/j3.py`
2. Olhe o denominador da taxa: o script divide pelo **total geral** de pedidos da Liga, não pelos pedidos de cada transportadora.
3. Corrija, rode de novo e confira: `make conferir c=j3`

Não mexa nos pedidos: o problema é o denominador da taxa.
