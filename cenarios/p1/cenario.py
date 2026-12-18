# -*- coding: utf-8 -*-
"""p1: a devolucao por transportadora, confundida pelo atraso (falta estratificar)."""
from liga.banco import executar, sql, valor
from liga.cenarios import Recusa, dados_intactos

RES = "chamados.devolucao_por_atraso"


def abrir():
    if valor("SELECT to_regclass('analytics.pedidos') IS NULL"):
        raise Recusa("os dados da Liga não estão carregados. Rode: make subir")
    executar("CREATE SCHEMA IF NOT EXISTS chamados; DROP TABLE IF EXISTS %s;" % RES)


def desfazer():
    executar("DROP TABLE IF EXISTS %s;" % RES)


def _referencia():
    df = sql("SELECT transportadora, atrasado, count(*) AS pedidos, "
             "sum((devolvido)::int)::float / count(*) AS taxa "
             "FROM analytics.pedidos GROUP BY transportadora, atrasado")
    return {(r.transportadora, bool(r.atrasado)): (int(r.pedidos), float(r.taxa))
            for r in df.itertuples()}


def conferir(aberto_em):
    r = [dados_intactos()]
    if valor("SELECT to_regclass('%s') IS NULL" % RES):
        r.append((False, "ainda não existe %s: rode o script (make rodar f=chamados/p1.py)" % RES))
        return r
    cols = set(sql("SELECT * FROM %s LIMIT 0" % RES).columns)
    if not {"transportadora", "atrasado", "pedidos", "taxa_devolucao"} <= cols:
        r.append((False, "%s precisa das colunas transportadora, atrasado, pedidos e taxa_devolucao "
                         "(a comparação por transportadora só é justa separando quem atrasou de quem não atrasou)" % RES))
        return r
    tab = sql("SELECT transportadora, atrasado, pedidos, taxa_devolucao FROM %s" % RES)
    ref = _referencia()
    do_aluno = {(x.transportadora, bool(x.atrasado)): (int(x.pedidos), float(x.taxa_devolucao))
                for x in tab.itertuples()}
    if set(do_aluno) != set(ref):
        r.append((False, "a tabela precisa de uma linha por transportadora E por atrasado (%d no total)" % len(ref)))
        return r
    ped_erra = [k for k in ref if do_aluno[k][0] != ref[k][0]]
    tx_erra = [k for k in ref if abs(do_aluno[k][1] - ref[k][1]) > 0.01]
    if ped_erra:
        r.append((False, "o número de pedidos de algum grupo (transportadora, atrasado) não bate"))
    else:
        r.append((True, "o número de pedidos de cada grupo bate"))
    if tx_erra:
        r.append((False, "a taxa de devolução de algum grupo não bate com os dados"))
    else:
        # mostra que, dentro de cada faixa de atraso, as taxas sao parecidas entre transportadoras
        nao = sorted(v[1] for k, v in ref.items() if not k[1])
        sim = sorted(v[1] for k, v in ref.items() if k[1])
        r.append((True, "a devolução segue o ATRASO, não a transportadora "
                        "(sem atraso ~%.0f%%, com atraso ~%.0f%% em todas)"
                        % (100 * (sum(nao) / len(nao)), 100 * (sum(sim) / len(sim)))))
    return r
