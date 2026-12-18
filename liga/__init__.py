# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks da entrega:

    from liga import sql, executar

    sql("SELECT ...")      -> um DataFrame com o resultado
    executar("CREATE ...") -> roda comandos no banco

A conferencia da entrega (make conferir) esta em liga/conferir.py.
"""
from liga.banco import executar, sql, valor   # noqa: F401
