# -*- coding: utf-8 -*-
"""
Extensao do capstone de Ciencia de Dados: le o MOMENTO congelado da Liga e
constroi a tabela analitica analytics.pedidos (uma linha por pedido),
ACRESCENTANDO as colunas de logistica e de marketing que o estudo de caso usa
(canal, transportadora, forma de pagamento, cupom, frete, peso, prazo, dias de
entrega, atraso e devolucao). Le liga.pedidos e liga.itens_pedidos e NUNCA
altera uma linha do momento.

Duas regras da Jornada, garantidas aqui:
  * o que vem do momento (pedido, cliente, data, UF, valor, categoria) sai
    IGUAL em qualquer maquina, porque o momento e uma foto imutavel;
  * o que a extensao acrescenta usa uma semente PROPRIA, derivada de 42 e do
    nome do curso, entao tambem sai igual em qualquer maquina.

Janela de analise: de 2026-03-05 (inicio do momento) a 2026-11-15. E uma foto
de um periodo em andamento, com o primeiro e o ultimo mes parciais (como todo
recorte de um periodo que ainda nao fechou) - por isso ~45 mil pedidos, nao os
50 mil do momento inteiro. A janela e fixa, e nao "os ultimos N dias", para o
baseline ser o mesmo para todas as equipes.

Uso (o make carregar/subir cuida disso, dentro do container jupyter):
    python gerador/extensao_ds_capstone.py
"""
from __future__ import annotations

import hashlib
import os

import numpy as np
import pandas as pd
import psycopg2
from psycopg2.extras import execute_values

SEMENTE = 42
NOME_CURSO = "ds_capstone"

# janela de analise sobre o momento (datas fixas; o primeiro e o ultimo mes
# ficam parciais de proposito)
JANELA_INICIO = "2026-03-05"
JANELA_FIM = "2026-11-15"

CANAIS = ("app", "site")
PESO_CANAL = (0.58, 0.42)
FORMAS = ("pix", "cartao_credito", "boleto", "cartao_debito")
PESO_FORMA = (0.40, 0.38, 0.14, 0.08)
# (nome, custo_por_kg, taxa_atraso) - fiel ao universo da Liga (extensao_modelagem)
TRANSPORTADORAS = (
    ("Rapido Bandeirante", 4.90, 0.10),
    ("TransMinas Cargas",  5.60, 0.12),
    ("Expresso Carioca",   6.20, 0.08),
    ("Sudeste Log",        7.80, 0.03),
    ("Barato Fretes",      3.20, 0.45),
)
# a Barato Fretes e barata, entao ganha boa fatia dos envios
PESO_TRANSP = (0.26, 0.18, 0.14, 0.10, 0.32)


def _semente_extensao():
    """Semente propria, derivada de 42 e do nome do curso (estavel entre maquinas)."""
    chave = ("%d:%s" % (SEMENTE, NOME_CURSO)).encode("utf-8")
    return int.from_bytes(hashlib.sha256(chave).digest()[:8], "big")


def _conexao():
    return psycopg2.connect(
        host=os.getenv("PGHOST", "postgres"),
        dbname=os.getenv("PGDATABASE", "liga_sudoers"),
        user=os.getenv("PGUSER", "sudoers"),
        password=os.getenv("PGPASSWORD", "password"),
    )


def ler_do_momento(con):
    """Le os pedidos da janela (do schema liga) e a categoria dominante de cada
    pedido (o item de maior valor). Devolve um DataFrame em ordem de id."""
    ped = pd.read_sql(
        "SELECT id AS pedido_id, id_pessoa AS cliente_id, dt_venda, "
        "valor_total AS valor, uf "
        "FROM liga.pedidos "
        "WHERE dt_venda::date BETWEEN %(ini)s AND %(fim)s "
        "ORDER BY id",
        con, params={"ini": JANELA_INICIO, "fim": JANELA_FIM})
    cat = pd.read_sql(
        "SELECT DISTINCT ON (id_pedido) id_pedido AS pedido_id, categoria "
        "FROM liga.itens_pedidos "
        "ORDER BY id_pedido, valor_total DESC, id_produto",
        con)
    df = ped.merge(cat, on="pedido_id", how="left")
    df["categoria"] = df["categoria"].fillna("Outros")
    df["dt_pedido"] = pd.to_datetime(df["dt_venda"]).dt.date
    df["valor"] = df["valor"].astype(float).round(2)
    return df.sort_values("pedido_id").reset_index(drop=True)


def acrescentar_colunas(df):
    """Acrescenta as colunas de logistica/marketing, com a semente propria.
    primeira_compra vem do proprio momento (o 1o pedido de cada cliente)."""
    rng = np.random.default_rng(_semente_extensao())
    n = len(df)

    # primeira compra: o pedido mais antigo de cada cliente (da propria base)
    ordem = df.sort_values(["cliente_id", "dt_venda", "pedido_id"])
    eh_primeira = ~ordem.duplicated("cliente_id")
    primeira = eh_primeira.reindex(df.index).fillna(False)
    df = df.copy()
    df["primeira_compra"] = primeira.to_numpy().astype(bool)

    canal_i = rng.choice(len(CANAIS), n, p=PESO_CANAL)
    forma_i = rng.choice(len(FORMAS), n, p=PESO_FORMA)
    transp_i = rng.choice(len(TRANSPORTADORAS), n, p=PESO_TRANSP)

    peso_kg = np.round(rng.gamma(1.8, 0.9, n) + 0.2, 2)

    # cupom: a app usa mais cupom; a primeira compra ganha cupom mais vezes
    p_cupom = 0.15 + 0.10 * (canal_i == 0) + 0.20 * df["primeira_compra"].to_numpy()
    cupom = rng.random(n) < p_cupom

    custo_kg = np.array([TRANSPORTADORAS[t][1] for t in transp_i])
    frete = np.round(custo_kg * peso_kg, 2)

    # prazo prometido: SP mais rapido; +/- 1 dia; preso entre 3 e 8
    prazo = np.where(df["uf"].to_numpy() == "SP", 5, 6) + rng.integers(-1, 2, n)
    prazo = np.clip(prazo, 3, 8)

    # atraso: depende sobretudo da transportadora, com um empurrao fora de SP
    taxa = np.array([TRANSPORTADORAS[t][2] for t in transp_i])
    p_atraso = np.clip(taxa + 0.03 * (df["uf"].to_numpy() != "SP"), 0.0, 0.95)
    atrasado = rng.random(n) < p_atraso
    extra = rng.integers(1, 6, n)
    dias_entrega = np.where(atrasado, prazo + extra,
                            np.clip(prazo - rng.integers(0, 2, n), 1, None))

    # devolucao: um pouco mais provavel quando o pedido atrasa
    p_dev = 0.04 + 0.06 * atrasado
    devolvido = rng.random(n) < p_dev

    df["canal"] = [CANAIS[i] for i in canal_i]
    df["forma_pagamento"] = [FORMAS[i] for i in forma_i]
    df["transportadora"] = [TRANSPORTADORAS[t][0] for t in transp_i]
    df["cupom"] = cupom.astype(bool)
    df["frete"] = frete.astype(float)
    df["peso_kg"] = peso_kg.astype(float)
    df["prazo_prometido_dias"] = prazo.astype(int)
    df["dias_entrega"] = dias_entrega.astype(int)
    df["atrasado"] = atrasado.astype(bool)
    df["devolvido"] = devolvido.astype(bool)
    return df


def gravar(con, df):
    cur = con.cursor()
    cur.execute("DROP SCHEMA IF EXISTS analytics CASCADE; CREATE SCHEMA analytics;")
    cur.execute('''
        CREATE TABLE analytics.pedidos (
            pedido_id            integer PRIMARY KEY,
            dt_pedido            date    NOT NULL,
            uf                   text    NOT NULL,
            canal                text    NOT NULL,
            categoria            text    NOT NULL,
            transportadora       text    NOT NULL,
            forma_pagamento      text    NOT NULL,
            cliente_id           integer NOT NULL,
            primeira_compra      boolean NOT NULL,
            cupom                boolean NOT NULL,
            valor                numeric(12,2) NOT NULL,
            frete                numeric(10,2) NOT NULL,
            peso_kg              numeric(8,2)  NOT NULL,
            prazo_prometido_dias integer NOT NULL,
            dias_entrega         integer NOT NULL,
            atrasado             boolean NOT NULL,
            devolvido            boolean NOT NULL
        );
    ''')
    cols = ["pedido_id", "dt_pedido", "uf", "canal", "categoria", "transportadora",
            "forma_pagamento", "cliente_id", "primeira_compra", "cupom", "valor",
            "frete", "peso_kg", "prazo_prometido_dias", "dias_entrega",
            "atrasado", "devolvido"]
    linhas = []
    for r in df.itertuples():
        linhas.append((
            int(r.pedido_id), str(r.dt_pedido), r.uf, r.canal, r.categoria, r.transportadora,
            r.forma_pagamento, int(r.cliente_id), bool(r.primeira_compra), bool(r.cupom),
            float(r.valor), float(r.frete), float(r.peso_kg), int(r.prazo_prometido_dias),
            int(r.dias_entrega), bool(r.atrasado), bool(r.devolvido),
        ))
    execute_values(cur,
        "INSERT INTO analytics.pedidos (%s) VALUES %%s" % ", ".join(cols),
        linhas, page_size=5000)
    cur.execute("CREATE INDEX ON analytics.pedidos (transportadora);")
    cur.execute("CREATE INDEX ON analytics.pedidos (dt_pedido);")
    con.commit()
    con.close()


def main():
    import warnings
    warnings.filterwarnings("ignore")
    con = _conexao()
    df = ler_do_momento(con)
    df = acrescentar_colunas(df)
    gravar(con, df)
    print("OK analytics.pedidos: %d pedidos (janela %s a %s)" % (len(df), JANELA_INICIO, JANELA_FIM))


if __name__ == "__main__":
    main()
