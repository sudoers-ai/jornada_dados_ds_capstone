# 🏗️ De onde vêm os dados

> ⬅️ [README principal](../README.md)

O capstone usa uma tabela só: **`analytics.pedidos`**, uma linha por pedido da
Liga Sudoers (um e-commerce que entrega em todo o país, sobretudo em SP, RJ e MG).

Ela **não é inventada pelo curso**: vem do **momento congelado** da Liga
(`ghcr.io/sudoers-ai/liga-dados`, veja [`liga.versao`](../liga.versao)). Na
primeira subida (`make subir`), o PostgreSQL carrega o momento (os schemas
`public` e `liga`, o universo inteiro da loja) e o curso constrói
`analytics.pedidos` a partir dele, com a extensão
[`gerador/extensao_ds_capstone.py`](../gerador/extensao_ds_capstone.py) (via
[`carregar.sh`](./carregar.sh)). O repositório é **autocontido**: não depende
de nenhum outro repo no ar.

A extensão **só lê o momento e acrescenta** as colunas de logística e de
marketing que o estudo de caso usa — nunca altera uma linha do momento.

**As duas regras da Jornada** estão garantidas aqui:

- **Dados do momento + semente fixa (42)**: o pedido, o cliente, a data, a UF e
  o valor saem do momento imutável; o que a extensão acrescenta usa uma semente
  própria, derivada de 42 e do nome do curso. Os dados saem **iguais em qualquer
  máquina**, para a conferência ser a mesma para todos.
- **Janela de datas fixa**: a análise é a **janela de 05/03/2026 a 15/11/2026**
  (não "os últimos N dias"). É uma foto de um período em andamento, com o
  primeiro e o último mês **parciais** — como todo recorte de um período que
  ainda não fechou. Por isso são **44.846 pedidos**, não os 50.000 do momento
  inteiro. Assim o baseline é o mesmo para todas as equipes.

## As colunas de `analytics.pedidos`

| Coluna | Tipo | O que é | De onde vem |
|---|---|---|---|
| `pedido_id` | integer | a chave do pedido | momento |
| `dt_pedido` | date | a data do pedido | momento |
| `uf` | text | a UF de entrega | momento |
| `categoria` | text | a categoria dominante do pedido (o item de maior valor) | momento |
| `cliente_id` | integer | o cliente | momento |
| `primeira_compra` | boolean | é a primeira compra do cliente? | momento (1º pedido de cada cliente) |
| `valor` | numeric | o valor do pedido | momento |
| `canal` | text | app ou site | extensão |
| `transportadora` | text | uma das cinco da Liga | extensão |
| `forma_pagamento` | text | pix, cartao_credito, boleto ou cartao_debito | extensão |
| `cupom` | boolean | usou cupom? | extensão |
| `frete` | numeric | o valor do frete | extensão |
| `peso_kg` | numeric | o peso | extensão |
| `prazo_prometido_dias` | integer | o prazo prometido | extensão |
| `dias_entrega` | integer | quantos dias a entrega levou | extensão |
| `atrasado` | boolean | `dias_entrega > prazo_prometido_dias` | extensão |
| `devolvido` | boolean | o pedido foi devolvido? | extensão |

São **44.846 pedidos**, **4.444 clientes** e **cinco transportadoras**. O
resto — qual decisão apoiar, qual indicador, qual método — é da equipe.

## Conferir o momento

O `make conferir-momento` confere, byte a byte, que os dados carregados batem
com o momento congelado (o universo intacto). Para recarregar do zero:
`make restaurar-momento`.
