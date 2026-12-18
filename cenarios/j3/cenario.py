# -*- coding: utf-8 -*-
"""j3: a taxa de atraso por transportadora (dividida pelo total geral, nao pelos pedidos da transportadora)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.atraso_por_transportadora"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT transportadora, count(*) AS pedidos, "
             "sum((atrasado)::int)::float / count(*) AS taxa "
             "FROM analytics.pedidos GROUP BY transportadora")
    return {r.transportadora: (int(r.pedidos), float(r.taxa)) for r in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/j3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"transportadora", "pedidos", "taxa_atraso"} <= cols:
        r.append((False, "%s precisa das colunas transportadora, pedidos e taxa_atraso" % RES))
        return r
    tab = sql("SELECT transportadora, pedidos, taxa_atraso FROM %s" % RES)
    ref = _referencia()
    do_aluno = {x.transportadora: (int(x.pedidos), float(x.taxa_atraso)) for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por transportadora (%d)" % len(ref)))
        return r
    ped_erra = [t for t in ref if do_aluno[t][0] != ref[t][0]]
    tx_erra = [t for t in ref if abs(do_aluno[t][1] - ref[t][1]) > 0.005]
    if ped_erra:
        r.append((False, "o número de pedidos de alguma transportadora não bate"))
    else:
        r.append((True, "o número de pedidos de cada transportadora bate"))
    if tx_erra:
        pior_a = max(do_aluno.items(), key=lambda kv: kv[1][1])
        pior_r = max(ref.items(), key=lambda kv: kv[1][1])
        r.append((False, "a taxa de atraso está achatada (a maior deu %.0f%%; o honesto é "
                         "atrasados ÷ pedidos DAQUELA transportadora: %s chega a %.0f%%)"
                         % (pior_a[1][1] * 100, pior_r[0], pior_r[1][1] * 100)))
    else:
        r.append((True, "a taxa de atraso é por transportadora (atrasados ÷ pedidos dela)"))
    return r
