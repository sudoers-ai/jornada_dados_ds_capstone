# -*- coding: utf-8 -*-
"""O placar da entrega: quais entregaveis do contrato ja estao na pasta."""
import glob
import os

from liga import contrato
from liga.banco import RAIZ, V, A, C, N, F

ENTREGA = os.path.join(RAIZ, "entrega")


def _presente(rel):
    caminho = os.path.join(ENTREGA, rel)
    if rel == contrato.PASTA_NOTEBOOKS:
        return bool(glob.glob(os.path.join(ENTREGA, rel, "*.ipynb")))
    return os.path.exists(caminho) and os.path.getsize(caminho) > 0


def progresso():
    # os dados carregados?
    from liga.banco import valor
    pedidos = valor("SELECT CASE WHEN to_regclass('analytics.pedidos') IS NULL THEN 0 ELSE (SELECT count(*) FROM analytics.pedidos) END")
    print("  %sdados%s     %s" % (N, F, ("%s%d pedidos da Liga carregados%s" % (V, pedidos, F)) if pedidos else ("%sa carregar: make subir%s" % (A, F))))
    print()
    feitas = 0
    for n, nome, arquivos in contrato.ETAPAS:
        falta = [a for a in arquivos if not _presente(a)]
        if not falta:
            estado = "%sOK entregue%s" % (V, F)
            feitas += 1
        else:
            estado = "%sfalta: %s%s" % (C, ", ".join(falta), F)
        print("  %d %-34s %s" % (n, nome, estado))
    total = len(contrato.ETAPAS)
    print()
    print("  %d de %d etapas do contrato com entregavel na pasta." % (feitas, total))
    if feitas == total:
        print("  %sTudo na pasta. Agora confira que roda e bate: make conferir%s" % (V, F))
    else:
        print("  %sComece pelos modelos: make gabarito. O contrato esta no README.md.%s" % (C, F))
    print()


if __name__ == "__main__":
    progresso()
