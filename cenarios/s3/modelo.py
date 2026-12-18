# -*- coding: utf-8 -*-
"""
Chamado s3: o uso de cupom.

Grava chamados.cupom_por_grupo com a taxa de uso de cupom. Rode:

    make rodar f=chamados/s3.py
"""
import pandas as pd

from liga.banco import motor, sql

# ⚠️ o problema esta aqui: o script entrega UM numero geral de uso de cupom. Essa
# media esconde que o cupom se concentra num grupo (app e primeira compra). Sem a
# quebra por canal e por primeira_compra, nao da para saber se o orcamento de
# cupom esta indo para onde deveria.
taxa = sql("SELECT sum((cupom)::int)::float / count(*) AS t, count(*) AS n FROM analytics.pedidos")

pd.DataFrame([{
    "canal": "geral",
    "primeira_compra": False,
    "pedidos": int(taxa["n"][0]),
    "taxa_cupom": float(taxa["t"][0]),
}]).to_sql("cupom_por_grupo", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ uso de cupom em chamados.cupom_por_grupo")
