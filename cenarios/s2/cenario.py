# -*- coding: utf-8 -*-
"""s2: os numeros oficiais, cada um calculado de um jeito (fonte unica)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.numeros_oficiais"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT round(sum(valor), 2) AS receita, count(*) AS pedidos, "
             "round(sum(valor) / count(*), 2) AS ticket FROM analytics.pedidos")
    return {
        "receita_total": float(df["receita"][0]),
        "pedidos": float(df["pedidos"][0]),
        "ticket_medio": float(df["ticket"][0]),
    }


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/s2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"metrica", "valor"} <= cols:
        r.append((False, "%s precisa das colunas metrica e valor" % RES))
        return r
    tab = sql("SELECT metrica, valor FROM %s" % RES)
    do_aluno = {str(x.metrica): float(x.valor) for x in tab.itertuples()}
    ref = _referencia()
    faltam = sorted(set(ref) - set(do_aluno))
    if faltam:
        r.append((False, "faltam métricas na tabela: %s" % ", ".join(faltam)))
        return r
    r.append((True, "as três métricas oficiais estão na tabela"))
    tol = {"receita_total": 1.0, "pedidos": 0.5, "ticket_medio": 0.5}
    erradas = [m for m in ref if abs(do_aluno[m] - ref[m]) > tol[m]]
    if erradas:
        esperado = ", ".join("%s=%.2f" % (m, ref[m]) for m in erradas)
        r.append((False, "estas métricas não batem com a fonte única (analytics.pedidos): %s "
                         "(esperado: %s)" % (", ".join(erradas), esperado)))
    else:
        r.append((True, "receita total R$ %.2f, %.0f pedidos e ticket R$ %.2f, todos da mesma fonte"
                        % (ref["receita_total"], ref["pedidos"], ref["ticket_medio"])))
    return r
