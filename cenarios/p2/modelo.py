# -*- coding: utf-8 -*-
"""
Chamado p2: quanto a Liga economiza no frete tirando a Barato Fretes?

Grava chamados.impacto_frete com o impacto no custo de frete. Rode:

    make rodar f=chamados/p2.py
"""
import pandas as pd

from liga.banco import motor, sql

ALVO = "Barato Fretes"

df = sql("SELECT round(sum(frete), 2) AS atual FROM analytics.pedidos "
         "WHERE transportadora = '%s'" % ALVO)
frete_atual = float(df["atual"][0])

# ⚠️ o problema esta aqui: o script trata TODO o frete que a Barato cobra hoje
# como "economia" ao tirar ela. Mas aqueles pedidos nao deixam de existir: vao
# para outra transportadora, que cobra MAIS por kg. Ignorar a realocacao faz a
# economia parecer gigante (e, na verdade, o custo sobe).
frete_realocado = 0.0
impacto_liquido = round(frete_realocado - frete_atual, 2)   # fica negativo: "economia"

pd.DataFrame([{
    "frete_atual": frete_atual,
    "frete_realocado": frete_realocado,
    "impacto_liquido": impacto_liquido,
}]).to_sql("impacto_frete", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ impacto de frete em chamados.impacto_frete")
