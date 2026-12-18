# -*- coding: utf-8 -*-
"""p2: o impacto no frete de tirar a Barato Fretes (realocacao, nao economia pura)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.impacto_frete"
ALTERNATIVA_KG = 4.90   # a transportadora substituta cobra R$ 4,90/kg (a mais barata depois da Barato)
ALVO = "Barato Fretes"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT round(sum(frete), 2) AS atual, round(sum(peso_kg) * %s, 2) AS realoc "
             "FROM analytics.pedidos WHERE transportadora = '%s'" % (ALTERNATIVA_KG, ALVO))
    atual = float(df["atual"][0])
    realoc = float(df["realoc"][0])
    return atual, realoc, round(realoc - atual, 2)


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/p2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"frete_atual", "frete_realocado", "impacto_liquido"} <= cols:
        r.append((False, "%s precisa das colunas frete_atual, frete_realocado e impacto_liquido" % RES))
        return r
    tab = sql("SELECT frete_atual, frete_realocado, impacto_liquido FROM %s" % RES)
    if len(tab) != 1:
        r.append((False, "%s deve ter uma única linha (o impacto total)" % RES))
        return r
    atual_a = float(tab["frete_atual"][0])
    realoc_a = float(tab["frete_realocado"][0])
    imp_a = float(tab["impacto_liquido"][0])
    atual, realoc, imp = _referencia()
    if abs(atual_a - atual) > 1.0:
        r.append((False, "o frete atual da %s não bate (esperado R$ %.2f)" % (ALVO, atual)))
    else:
        r.append((True, "o frete atual da %s está certo (R$ %.2f)" % (ALVO, atual)))
    if abs(realoc_a - realoc) > 1.0:
        r.append((False, "o frete realocado não bate: é o peso desses pedidos × R$ %.2f/kg (esperado R$ %.2f)"
                         % (ALTERNATIVA_KG, realoc)))
    else:
        r.append((True, "o frete realocado usa a substituta (R$ %.2f)" % realoc))
    if abs(imp_a - imp) > 1.0:
        r.append((False, "o impacto líquido não bate. Tirar a Barato não economiza o frete dela: "
                         "aqueles pedidos vão para uma transportadora mais cara. O impacto é "
                         "realocado − atual = R$ %.2f (um AUMENTO de custo)" % imp))
    else:
        r.append((True, "o impacto líquido é realocado − atual (R$ %.2f): tirar a Barato encarece o frete" % imp))
    return r
