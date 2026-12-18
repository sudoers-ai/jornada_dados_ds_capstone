# -*- coding: utf-8 -*-
"""
Chamado j1: o ticket medio por canal.

Grava chamados.ticket_por_canal com o numero de pedidos e o ticket medio de
cada canal. Rode:

    make rodar f=chamados/j1.py
"""
from liga.banco import motor, sql

df = sql("SELECT canal, count(*) AS pedidos, sum(valor) AS receita, "
         "count(DISTINCT cliente_id) AS clientes FROM analytics.pedidos GROUP BY canal")

# ⚠️ o problema esta aqui: "ticket medio" e quanto rende CADA PEDIDO, mas a conta
# abaixo divide a receita pelo numero de CLIENTES. Como um cliente faz varios
# pedidos, o numero sai inflado.
df["ticket_medio"] = (df["receita"] / df["clientes"]).round(2)

df[["canal", "pedidos", "ticket_medio"]].to_sql(
    "ticket_por_canal", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d canais em chamados.ticket_por_canal" % len(df))
