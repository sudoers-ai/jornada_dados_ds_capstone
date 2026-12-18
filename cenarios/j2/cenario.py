# -*- coding: utf-8 -*-
"""j2: a receita por categoria (uma categoria fica de fora, lista escrita a mao)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.receita_por_categoria"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT categoria, round(sum(valor), 2) AS receita "
             "FROM analytics.pedidos GROUP BY categoria")
    return {r.categoria: float(r.receita) for r in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/j2.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"categoria", "receita"} <= cols:
        r.append((False, "%s precisa das colunas categoria e receita" % RES))
        return r
    tab = sql("SELECT categoria, receita FROM %s" % RES)
    ref = _referencia()
    do_aluno = {x.categoria: float(x.receita) for x in tab.itertuples()}
    faltam = sorted(set(ref) - set(do_aluno))
    if faltam:
        r.append((False, "faltam categorias na tabela: %s" % ", ".join(faltam)))
    else:
        r.append((True, "as %d categorias estão na tabela" % len(ref)))
    erradas = [c for c in ref if c in do_aluno and abs(do_aluno[c] - ref[c]) > 1.0]
    if faltam or erradas:
        r.append((False, "a receita de alguma categoria não bate com os dados"))
        return r
    r.append((True, "a receita de cada categoria bate com os dados"))
    total_aluno = round(sum(do_aluno.values()), 2)
    total_ref = round(sum(ref.values()), 2)
    if abs(total_aluno - total_ref) > 1.0:
        r.append((False, "a soma geral (R$ %.2f) não fecha com o faturamento (R$ %.2f)"
                         % (total_aluno, total_ref)))
    else:
        r.append((True, "a soma geral fecha com o faturamento (R$ %.2f)" % total_ref))
    return r
