# -*- coding: utf-8 -*-
"""p3: a receita mensal com meses parciais (o primeiro e o ultimo mes nao estao completos)."""
import pandas as pd

from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.receita_mensal"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    lim = sql("SELECT min(dt_pedido) AS ini, max(dt_pedido) AS fim FROM analytics.pedidos")
    ini = pd.Timestamp(lim["ini"][0])
    fim = pd.Timestamp(lim["fim"][0])
    df = sql("SELECT to_char(dt_pedido, 'YYYY-MM') AS mes, round(sum(valor), 2) AS receita "
             "FROM analytics.pedidos GROUP BY 1")
    ref = {}
    for row in df.itertuples():
        inicio_mes = pd.Timestamp(row.mes + "-01")
        fim_mes = inicio_mes + pd.offsets.MonthEnd(0)
        completo = (inicio_mes >= ini) and (fim_mes <= fim)
        ref[row.mes] = (float(row.receita), bool(completo))
    return ref


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/p3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"mes", "receita", "completo"} <= cols:
        r.append((False, "%s precisa das colunas mes, receita e completo" % RES))
        return r
    tab = sql("SELECT mes, receita, completo FROM %s" % RES)
    ref = _referencia()
    do_aluno = {str(x.mes): (float(x.receita), bool(x.completo)) for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por mês (%s)" % ", ".join(sorted(ref))))
        return r
    rec_erra = [m for m in ref if abs(do_aluno[m][0] - ref[m][0]) > 1.0]
    comp_erra = [m for m in ref if do_aluno[m][1] != ref[m][1]]
    if rec_erra:
        r.append((False, "a receita de algum mês não bate com os dados"))
    else:
        r.append((True, "a receita de cada mês bate com os dados"))
    parciais = sorted(m for m in ref if not ref[m][1])
    if comp_erra:
        r.append((False, "o campo 'completo' está errado: os meses parciais são %s "
                         "(o primeiro começa no meio e o último tem poucos dias), e não devem ser lidos como queda"
                         % ", ".join(parciais)))
    else:
        r.append((True, "os meses parciais estão marcados (completo=false em %s): a 'queda' é só o mês incompleto"
                        % ", ".join(parciais)))
    return r
