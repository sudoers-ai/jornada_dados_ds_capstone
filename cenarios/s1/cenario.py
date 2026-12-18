# -*- coding: utf-8 -*-
"""s1: a incerteza do ticket medio de um segmento pequeno (sem intervalo de confianca)."""
import math

from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.estimativa_ticket"
# o segmento da decisao: clientes de primeira compra, no RJ, que usaram cupom
FILTRO = "primeira_compra AND uf = 'RJ' AND cupom"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT count(*) AS n, avg(valor) AS m, stddev_samp(valor) AS s "
             "FROM analytics.pedidos WHERE %s" % FILTRO)
    n = int(df["n"][0])
    m = float(df["m"][0])
    s = float(df["s"][0])
    meia = 1.96 * s / math.sqrt(n)
    return n, round(m, 2), round(m - meia, 2), round(m + meia, 2), round(meia, 2)


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/s1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"ticket_medio", "ic_inferior", "ic_superior", "n"} <= cols:
        r.append((False, "%s precisa das colunas ticket_medio, ic_inferior, ic_superior e n" % RES))
        return r
    tab = sql("SELECT ticket_medio, ic_inferior, ic_superior, n FROM %s" % RES)
    if len(tab) != 1:
        r.append((False, "%s deve ter uma única linha (a estimativa do segmento)" % RES))
        return r
    tk = float(tab["ticket_medio"][0])
    lo = float(tab["ic_inferior"][0])
    hi = float(tab["ic_superior"][0])
    na = int(tab["n"][0])
    n, m, ref_lo, ref_hi, meia = _referencia()
    if na != n:
        r.append((False, "o n do segmento não bate (esperado %d pedidos)" % n))
        return r
    if abs(tk - m) > 0.5:
        r.append((False, "o ticket médio do segmento não bate (esperado R$ %.2f)" % m))
    else:
        r.append((True, "o ticket médio do segmento está certo (R$ %.2f, com n=%d)" % (m, n)))
    if hi - lo < 1.0:
        r.append((False, "a faixa está zerada: a diretoria precisa do intervalo de confiança de 95%% "
                         "(média ± 1,96 × desvio ÷ raiz de n), não só do ponto"))
    elif abs(lo - ref_lo) > 1.0 or abs(hi - ref_hi) > 1.0:
        r.append((False, "o intervalo de 95%% não bate (esperado de R$ %.2f a R$ %.2f, ~± R$ %.2f)"
                         % (ref_lo, ref_hi, meia)))
    else:
        r.append((True, "o intervalo de 95%% abre em torno do ponto (de R$ %.2f a R$ %.2f, ± R$ %.2f)"
                        % (ref_lo, ref_hi, meia)))
    return r
