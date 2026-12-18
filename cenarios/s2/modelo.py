# -*- coding: utf-8 -*-
"""
Chamado s2: os numeros oficiais da apresentacao.

Grava chamados.numeros_oficiais com a receita total, o numero de pedidos e o
ticket medio. Rode:

    make rodar f=chamados/s2.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: cada numero sai de uma consulta diferente, com um
# filtro proprio, entao eles nao conversam entre si:
#   - receita_total soma so os pedidos NAO devolvidos (fica menor que a de verdade);
#   - pedidos conta CLIENTES distintos, nao pedidos (fica muito menor);
#   - ticket_medio usa so os pedidos com cupom (uma fatia, nao o geral).
receita = sql("SELECT round(sum(valor), 2) AS v FROM analytics.pedidos WHERE NOT devolvido")["v"][0]
pedidos = sql("SELECT count(DISTINCT cliente_id) AS v FROM analytics.pedidos")["v"][0]
ticket = sql("SELECT round(avg(valor), 2) AS v FROM analytics.pedidos WHERE cupom")["v"][0]

pd.DataFrame([
    {"metrica": "receita_total", "valor": float(receita)},
    {"metrica": "pedidos", "valor": float(pedidos)},
    {"metrica": "ticket_medio", "valor": float(ticket)},
]).to_sql("numeros_oficiais", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ 3 métricas em chamados.numeros_oficiais")
