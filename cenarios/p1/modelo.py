# -*- coding: utf-8 -*-
"""
Chamado p1: a devolucao por transportadora.

Grava chamados.devolucao_por_atraso com a taxa de devolucao de cada
transportadora. Rode:

    make rodar f=chamados/p1.py
"""
from liga.banco import motor, sql

# ⚠️ o problema esta aqui: a tabela so agrupa por transportadora. Isso compara a
# Barato Fretes (que atrasa muito) com as outras sem separar quem atrasou de
# quem nao atrasou — e a devolucao sobe quando o pedido atrasa. Assim a culpa
# cai na transportadora, quando o que manda e o atraso.
df = sql("SELECT transportadora, count(*) AS pedidos, "
         "sum((devolvido)::int)::float / count(*) AS taxa_devolucao "
         "FROM analytics.pedidos GROUP BY transportadora")

df[["transportadora", "pedidos", "taxa_devolucao"]].to_sql(
    "devolucao_por_atraso", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d transportadoras em chamados.devolucao_por_atraso" % len(df))
