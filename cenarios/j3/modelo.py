# -*- coding: utf-8 -*-
"""
Chamado j3: a taxa de atraso por transportadora.

Grava chamados.atraso_por_transportadora com o numero de pedidos e a taxa de
atraso de cada transportadora. Rode:

    make rodar f=chamados/j3.py
"""
from liga.banco import motor, sql

# ⚠️ o problema esta aqui: a taxa de cada transportadora deveria ser "atrasados
# dela / pedidos dela". Mas o script divide pelo TOTAL GERAL de pedidos da Liga,
# entao todas as taxas saem pequenas e a comparacao fica achatada.
total_geral = sql("SELECT count(*) AS n FROM analytics.pedidos")["n"][0]

df = sql("SELECT transportadora, count(*) AS pedidos, sum((atrasado)::int) AS atrasados "
         "FROM analytics.pedidos GROUP BY transportadora")
df["taxa_atraso"] = (df["atrasados"] / total_geral).round(4)

df[["transportadora", "pedidos", "taxa_atraso"]].to_sql(
    "atraso_por_transportadora", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d transportadoras em chamados.atraso_por_transportadora" % len(df))
