# -*- coding: utf-8 -*-
"""Conexao com os dados da Liga (PostgreSQL)."""
import os
import warnings

import pandas as pd
import psycopg2
from sqlalchemy import create_engine, text

warnings.filterwarnings("ignore", category=UserWarning)

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

_CFG = dict(host=os.getenv("PGHOST", "postgres"), dbname=os.getenv("PGDATABASE", "liga_sudoers"),
            user=os.getenv("PGUSER", "sudoers"), password=os.getenv("PGPASSWORD", "password"))
_MOTOR = None


def motor():
    global _MOTOR
    if _MOTOR is None:
        _MOTOR = create_engine("postgresql+psycopg2://%(user)s:%(password)s@%(host)s/%(dbname)s" % _CFG)
    return _MOTOR


def sql(consulta, **parametros):
    """Roda um SELECT e devolve um DataFrame."""
    with motor().connect() as con:
        return pd.read_sql(text(consulta), con, params=parametros or None)


def valor(consulta):
    """Roda um SELECT que devolve UM valor."""
    con = psycopg2.connect(**_CFG)
    con.autocommit = True
    try:
        cur = con.cursor()
        cur.execute(consulta)
        linha = cur.fetchone()
        return linha[0] if linha else None
    finally:
        con.close()


def executar(comandos):
    """Roda um ou mais comandos SQL."""
    con = psycopg2.connect(**_CFG)
    con.autocommit = True
    try:
        cur = con.cursor()
        cur.execute(comandos)
    finally:
        con.close()
