# -*- coding: utf-8 -*-
"""
make gabarito - o ponto de partida da equipe.

No capstone NAO ha gabarito de respostas: a decisao, a analise e a
recomendacao sao da equipe, e a nota e da banca (contrato/rubrica.md). A
entrega de referencia que passa o conferir fica com a banca, nao no
repositorio, para a avaliacao valer.

O que este comando faz e copiar os MODELOS do contrato para a pasta entrega/,
para a equipe preencher. Ele nao sobrescreve o que ja existe (use --forcar).

    python -m liga.gabarito [--forcar]
"""
import os
import shutil
import sys

from liga.banco import RAIZ, V, A, C, N, F

ORIGEM = os.path.join(RAIZ, "contrato", "modelo_entrega")
DESTINO = os.path.join(RAIZ, "entrega")


def aplicar(forcar=False):
    print()
    print("%sModelos da entrega%s  (o capstone nao tem gabarito de respostas:" % (N, F))
    print("a analise e a recomendacao sao da equipe, e a nota e da banca.)")
    print()
    copiados, pulados = 0, 0
    for raiz, _, nomes in os.walk(ORIGEM):
        rel = os.path.relpath(raiz, ORIGEM)
        destino_dir = os.path.join(DESTINO, rel) if rel != "." else DESTINO
        os.makedirs(destino_dir, exist_ok=True)
        for nome in nomes:
            orig = os.path.join(raiz, nome)
            dest = os.path.join(destino_dir, nome)
            if os.path.exists(dest) and not forcar:
                print("  %s- ja existe, mantido:%s %s" % (C, F, os.path.relpath(dest, DESTINO)))
                pulados += 1
                continue
            shutil.copy2(orig, dest)
            print("  %sOK copiado:%s %s" % (V, F, os.path.relpath(dest, DESTINO)))
            copiados += 1
    print()
    print("  %d modelo(s) em entrega/. %d mantido(s)." % (copiados, pulados))
    if pulados and not forcar:
        print("  %sPara sobrescrever tudo pelo modelo: make gabarito args=--forcar%s" % (C, F))
    print()
    print("  Agora: leia o contrato (README.md), preencha os modelos, rode o")
    print("  notebook e confira com %smake conferir%s." % (N, F))
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(aplicar("--forcar" in sys.argv))
