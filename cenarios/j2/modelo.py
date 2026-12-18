# -*- coding: utf-8 -*-
"""
Chamado j2: a receita por categoria.

Grava chamados.receita_por_categoria com a receita de cada categoria. Rode:

    make rodar f=chamados/j2.py
"""
from liga.banco import motor, sql

# ⚠️ o problema esta aqui: a lista de categorias foi escrita a mao e esqueceu
# uma delas. O WHERE abaixo so soma as que estao na lista, entao uma categoria
# some do relatorio e o total nao fecha.
CATEGORIAS = ("Eletronicos", "Vestuario", "Livros", "Alimentos", "Moveis",
              "Informatica", "Beleza", "Esportes", "Brinquedos", "Automotivo",
              "Ferramentas")

lista = "', '".join(CATEGORIAS)
df = sql("SELECT categoria, round(sum(valor), 2) AS receita FROM analytics.pedidos "
         "WHERE categoria IN ('%s') GROUP BY categoria" % lista)

df[["categoria", "receita"]].to_sql(
    "receita_por_categoria", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d categorias em chamados.receita_por_categoria" % len(df))
