# -*- coding: utf-8 -*-
"""
Chamado s1: a estimativa do ticket medio de um segmento pequeno.

Grava chamados.estimativa_ticket com o ponto e o intervalo de confianca. Rode:

    make rodar f=chamados/s1.py
"""
import pandas as pd

from liga.banco import motor, sql

FILTRO = "primeira_compra AND uf = 'RJ' AND cupom"

df = sql("SELECT count(*) AS n, round(avg(valor), 2) AS m FROM analytics.pedidos WHERE %s" % FILTRO)
n = int(df["n"][0])
ponto = float(df["m"][0])

# ⚠️ o problema esta aqui: a estimativa vem sem intervalo. O inferior e o superior
# sao iguais ao ponto, como se nao houvesse incerteza — mas sao poucos pedidos, e
# a diretoria precisa da MARGEM para decidir.
ic_inferior = ponto
ic_superior = ponto

pd.DataFrame([{
    "ticket_medio": ponto,
    "ic_inferior": ic_inferior,
    "ic_superior": ic_superior,
    "n": n,
}]).to_sql("estimativa_ticket", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ estimativa em chamados.estimativa_ticket (n=%d)" % n)
