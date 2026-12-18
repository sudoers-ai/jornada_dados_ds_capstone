# -*- coding: utf-8 -*-
"""s3: o uso de cupom medio esconde onde ele se concentra (falta quebrar por grupo)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.cupom_por_grupo"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT canal, primeira_compra, count(*) AS pedidos, "
             "sum((cupom)::int)::float / count(*) AS taxa "
             "FROM analytics.pedidos GROUP BY canal, primeira_compra")
    return {(r.canal, bool(r.primeira_compra)): (int(r.pedidos), float(r.taxa))
            for r in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/s3.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"canal", "primeira_compra", "pedidos", "taxa_cupom"} <= cols:
        r.append((False, "%s precisa das colunas canal, primeira_compra, pedidos e taxa_cupom "
                         "(a média geral esconde onde o cupom se concentra)" % RES))
        return r
    tab = sql("SELECT canal, primeira_compra, pedidos, taxa_cupom FROM %s" % RES)
    ref = _referencia()
    do_aluno = {(x.canal, bool(x.primeira_compra)): (int(x.pedidos), float(x.taxa_cupom))
                for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por canal E por primeira_compra (%d no total)" % len(ref)))
        return r
    ped_erra = [k for k in ref if do_aluno[k][0] != ref[k][0]]
    tx_erra = [k for k in ref if abs(do_aluno[k][1] - ref[k][1]) > 0.01]
    if ped_erra:
        r.append((False, "o número de pedidos de algum grupo não bate"))
    else:
        r.append((True, "o número de pedidos de cada grupo bate"))
    if tx_erra:
        r.append((False, "a taxa de cupom de algum grupo não bate com os dados"))
    else:
        maior = max(ref.items(), key=lambda kv: kv[1][1])
        menor = min(ref.items(), key=lambda kv: kv[1][1])
        r.append((True, "a quebra mostra onde o cupom se concentra (%s/%s ~%.0f%% vs %s/%s ~%.0f%%)"
                        % (maior[0][0], "1ª compra" if maior[0][1] else "recorrente", 100 * maior[1][1],
                           menor[0][0], "1ª compra" if menor[0][1] else "recorrente", 100 * menor[1][1])))
    return r
