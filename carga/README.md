# 🏗️ De onde vêm os dados

> ⬅️ [README principal](../README.md)

O capstone usa uma tabela só: **`analytics.pedidos`**, uma linha por pedido da
Liga Sudoers (um e-commerce que entrega em SP, MG e RJ).

Ela é gerada por [`gerar_dados.py`](./gerar_dados.py), direto no PostgreSQL,
quando você roda `make subir` (via [`carregar.sh`](./carregar.sh)). O
repositório é **autocontido**: não depende de nenhum outro repo no ar.

**As duas regras da Jornada** estão garantidas aqui:

- **Semente fixa (42) e versões fixas** (`ferramentas/requirements.txt`): os
  dados saem iguais em qualquer máquina, para a conferência ser a mesma para
  todos.
- **Janela de datas fixa**: os 180 dias que terminam em **2026-09-01**, e não
  "os últimos 180 dias". Assim o baseline é o mesmo para todas as equipes.

## As colunas de `analytics.pedidos`

| Coluna | Tipo | O que é |
|---|---|---|
| `pedido_id` | integer | a chave do pedido |
| `dt_pedido` | date | a data do pedido |
| `uf` | text | SP, MG ou RJ |
| `canal` | text | app ou site |
| `categoria` | text | a categoria do produto |
| `transportadora` | text | uma das cinco da Liga |
| `forma_pagamento` | text | pix, cartao_credito, boleto ou cartao_debito |
| `cliente_id` | integer | o cliente |
| `primeira_compra` | boolean | é a primeira compra do cliente? |
| `cupom` | boolean | usou cupom? |
| `valor` | numeric | o valor do pedido |
| `frete` | numeric | o valor do frete |
| `peso_kg` | numeric | o peso |
| `prazo_prometido_dias` | integer | o prazo prometido |
| `dias_entrega` | integer | quantos dias a entrega levou |
| `atrasado` | boolean | `dias_entrega > prazo_prometido_dias` |
| `devolvido` | boolean | o pedido foi devolvido? |

São 45.000 pedidos, 5.000 clientes, cinco transportadoras. O resto — qual
decisão apoiar, qual indicador, qual método — é da equipe.
