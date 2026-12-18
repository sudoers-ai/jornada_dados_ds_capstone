# -*- coding: utf-8 -*-
"""j1: o ticket medio por canal (divisao pelo numero de clientes, nao de pedidos)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.ticket_por_canal"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT canal, count(*) AS pedidos, sum(valor) / count(*) AS ticket "
             "FROM analytics.pedidos GROUP BY canal")
    return {r.canal: (int(r.pedidos), float(r.ticket)) for r in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/j1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"canal", "pedidos", "ticket_medio"} <= cols:
        r.append((False, "%s precisa das colunas canal, pedidos e ticket_medio" % RES))
        return r
    tab = sql("SELECT canal, pedidos, ticket_medio FROM %s" % RES)
    ref = _referencia()
    do_aluno = {x.canal: (int(x.pedidos), float(x.ticket_medio)) for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por canal (%s)" % ", ".join(sorted(ref))))
        return r
    ped_erra = [c for c in ref if do_aluno[c][0] != ref[c][0]]
    tk_erra = [c for c in ref if abs(do_aluno[c][1] - ref[c][1]) > 0.5]
    if ped_erra:
        r.append((False, "o número de pedidos de %s não bate" % ", ".join(ped_erra)))
    else:
        r.append((True, "o número de pedidos de cada canal bate"))
    if tk_erra:
        pior = max(do_aluno.values(), key=lambda v: v[1])[1]
        r.append((False, "o ticket médio ainda está inflado (um canal deu R$ %.0f; "
                         "o honesto é receita ÷ número de PEDIDOS, ~R$ %.0f)"
                         % (pior, max(v[1] for v in ref.values()))))
    else:
        r.append((True, "o ticket médio é receita ÷ pedidos (sem inflar pela conta de clientes)"))
    return r
