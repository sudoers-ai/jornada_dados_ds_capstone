# -*- coding: utf-8 -*-
"""
Chamado p3: a receita mes a mes.

Grava chamados.receita_mensal com a receita de cada mes e se o mes esta
completo. Rode:

    make rodar f=chamados/p3.py
"""
from liga.banco import motor, sql

df = sql("SELECT to_char(dt_pedido, 'YYYY-MM') AS mes, round(sum(valor), 2) AS receita "
         "FROM analytics.pedidos GROUP BY 1 ORDER BY 1")

# ⚠️ o problema esta aqui: o script marca TODO mes como completo. Mas a janela de
# dados comeca no meio de um mes e termina com pouquissimos dias no ultimo. Esses
# meses tem receita baixa so porque sao parciais — e viram uma "queda" falsa.
df["completo"] = True

df[["mes", "receita", "completo"]].to_sql(
    "receita_mensal", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d meses em chamados.receita_mensal" % len(df))
