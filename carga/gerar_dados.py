# -*- coding: utf-8 -*-
"""
Gera os dados da Liga Sudoers que o capstone usa, DIRETO no PostgreSQL.

Repositorio autocontido: este gerador nao depende de nenhum outro repo. Ele
produz uma visao analitica ja pronta (uma linha por pedido), suficiente para
estudar uma decisao de negocio da Liga.

Duas regras da Jornada, garantidas aqui:
  * semente FIXA (42) e versoes fixas (requirements.txt): os dados saem
    IGUAIS em qualquer maquina, para a conferencia ser a mesma para todos;
  * a janela de datas e fixa (os 180 dias que terminam em 2026-09-01), e nao
    "os ultimos 180 dias", pelo mesmo motivo.

Universo fiel ao resto da Jornada (mesma semente, mesmos nomes): a Liga e um
e-commerce que entrega em SP, MG e RJ, por cinco transportadoras.

Uso (o make carregar cuida disso):
    python carga/gerar_dados.py
"""
from __future__ import annotations

import os
import numpy as np
import psycopg2
from psycopg2.extras import execute_values

SEMENTE = 42
N_PEDIDOS = 45000
N_CLIENTES = 5000
DATA_FIM = np.datetime64("2026-09-01")
DIAS = 180

UFS = ("SP", "MG", "RJ")
PESO_UF = (0.60, 0.22, 0.18)
CANAIS = ("app", "site")
PESO_CANAL = (0.58, 0.42)
FORMAS = ("pix", "cartao_credito", "boleto", "cartao_debito")
PESO_FORMA = (0.40, 0.38, 0.14, 0.08)
CATEGORIAS = ("Eletronicos", "Vestuario", "Livros", "Alimentos", "Moveis",
              "Informatica", "Beleza", "Esportes", "Brinquedos", "Ferramentas")
# (nome, custo_por_kg, taxa_atraso) - fiel a gerador/extensao_modelagem.py
TRANSPORTADORAS = (
    ("Rapido Bandeirante", 4.90, 0.10),
    ("TransMinas Cargas",  5.60, 0.12),
    ("Expresso Carioca",   6.20, 0.08),
    ("Sudeste Log",        7.80, 0.03),
    ("Barato Fretes",      3.20, 0.45),
)
# a Barato Fretes e barata, entao ganha boa fatia dos envios
PESO_TRANSP = (0.26, 0.18, 0.14, 0.10, 0.32)


def gerar():
    rng = np.random.default_rng(SEMENTE)
    n = N_PEDIDOS
    dias = rng.integers(0, DIAS, n)
    dt_pedido = DATA_FIM - dias.astype("timedelta64[D]")
    uf = rng.choice(len(UFS), n, p=PESO_UF)
    canal = rng.choice(len(CANAIS), n, p=PESO_CANAL)
    forma = rng.choice(len(FORMAS), n, p=PESO_FORMA)
    categoria = rng.choice(len(CATEGORIAS), n)
    transp = rng.choice(len(TRANSPORTADORAS), n, p=PESO_TRANSP)
    cliente = rng.integers(1, N_CLIENTES + 1, n)

    # valor e peso do pedido
    valor = np.round(rng.gamma(2.2, 90.0, n) + 25.0, 2)
    peso_kg = np.round(rng.gamma(1.8, 0.9, n) + 0.2, 2)

    # cupom: a app usa mais cupom; primeira compra ganha cupom mais vezes
    primeira = rng.random(n) < 0.18
    p_cupom = 0.15 + 0.10 * (canal == 0) + 0.20 * primeira
    cupom = rng.random(n) < p_cupom
    frete = np.round(np.array([TRANSPORTADORAS[t][1] for t in transp]) * peso_kg, 2)

    # prazo prometido: 3 a 7 dias conforme UF (SP mais rapido)
    prazo = np.array([5, 6, 6])[uf] + rng.integers(-1, 2, n)
    prazo = np.clip(prazo, 3, 8)

    # atraso: depende sobretudo da transportadora (taxa_atraso), com um empurrao
    # pequeno fora de SP. Determinista pela semente.
    taxa = np.array([TRANSPORTADORAS[t][2] for t in transp])
    p_atraso = np.clip(taxa + 0.03 * (uf != 0), 0.0, 0.95)
    atrasado = rng.random(n) < p_atraso
    # dias de entrega: dentro do prazo quando no prazo; alguns dias a mais quando atrasa
    extra = rng.integers(1, 6, n)
    dias_entrega = np.where(atrasado, prazo + extra, np.clip(prazo - rng.integers(0, 2, n), 1, None))

    # devolucao: um pouco mais provavel quando atrasa
    p_dev = 0.04 + 0.06 * atrasado
    devolvido = rng.random(n) < p_dev

    pedidos = []
    for i in range(n):
        pedidos.append((
            i + 1,
            str(dt_pedido[i].astype("datetime64[D]")),
            UFS[uf[i]], CANAIS[canal[i]], CATEGORIAS[categoria[i]],
            TRANSPORTADORAS[transp[i]][0], FORMAS[forma[i]],
            int(cliente[i]), bool(primeira[i]), bool(cupom[i]),
            float(valor[i]), float(frete[i]), float(peso_kg[i]),
            int(prazo[i]), int(dias_entrega[i]),
            bool(atrasado[i]), bool(devolvido[i]),
        ))
    return pedidos


def carregar(pedidos):
    cfg = dict(host=os.getenv("PGHOST", "postgres"), dbname=os.getenv("PGDATABASE", "liga_sudoers"),
               user=os.getenv("PGUSER", "sudoers"), password=os.getenv("PGPASSWORD", "password"))
    con = psycopg2.connect(**cfg)
    con.autocommit = True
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
            valor                numeric(10,2) NOT NULL,
            frete                numeric(10,2) NOT NULL,
            peso_kg              numeric(8,2)  NOT NULL,
            prazo_prometido_dias integer NOT NULL,
            dias_entrega         integer NOT NULL,
            atrasado             boolean NOT NULL,
            devolvido            boolean NOT NULL
        );
    ''')
    execute_values(cur, '''
        INSERT INTO analytics.pedidos (
            pedido_id, dt_pedido, uf, canal, categoria, transportadora, forma_pagamento,
            cliente_id, primeira_compra, cupom, valor, frete, peso_kg,
            prazo_prometido_dias, dias_entrega, atrasado, devolvido
        ) VALUES %s
    ''', pedidos, page_size=5000)
    cur.execute("CREATE INDEX ON analytics.pedidos (transportadora);")
    cur.execute("CREATE INDEX ON analytics.pedidos (dt_pedido);")
    con.close()


if __name__ == "__main__":
    carregar(gerar())
    print("OK analytics.pedidos: %d pedidos" % N_PEDIDOS)
