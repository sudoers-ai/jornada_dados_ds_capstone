# -*- coding: utf-8 -*-
"""
Ferramenta de quem MANTEM o repositorio. Roda o make conferir contra:

  * uma entrega VAZIA (tem de reprovar: a regra "nao passa so por subir");
  * cada entrega incompleta <...>.errada* das solucoes (tem de reprovar);
  * a entrega de REFERENCIA das solucoes (tem de passar).

As solucoes ficam num repositorio privado. No repo, aponte-as com:

    make testar-trilha s=/home/.../solucoes/jornada_dados_ds_capstone

Sem s=, roda so o teste da entrega vazia.
"""
import os
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import V, R, F  # noqa: E402
from liga.conferir import Conferencia  # noqa: E402


def confere(pasta):
    """Devolve True se o conferir PASSOU (exit 0)."""
    return Conferencia(pasta).rodar_tudo() == 0


def esperar(nome, pasta, deve_passar):
    passou = confere(pasta)
    ok = (passou == deve_passar)
    alvo = "passar" if deve_passar else "reprovar"
    print("\n%s%s%s  %s (esperado: %s; %s)\n" % (
        V if ok else R, "PASS" if ok else "FALHA", F, nome, alvo,
        "passou" if passou else "reprovou"))
    return ok


def main():
    solucoes = None
    if "--solucoes" in sys.argv:
        solucoes = sys.argv[sys.argv.index("--solucoes") + 1]
    tudo_ok = True

    # 1. entrega vazia -> tem de reprovar
    vazia = tempfile.mkdtemp(prefix="entrega_vazia_", dir=os.path.join(RAIZ, "saida") if os.path.isdir(os.path.join(RAIZ, "saida")) else None)
    try:
        tudo_ok &= esperar("entrega vazia", vazia, deve_passar=False)
    finally:
        shutil.rmtree(vazia, ignore_errors=True)

    if not solucoes:
        print("Sem --solucoes: rodei so o teste da entrega vazia.")
        return 0 if tudo_ok else 1

    base = solucoes if os.path.isabs(solucoes) else os.path.join(RAIZ, solucoes)
    # 2. as incompletas <...>.errada*
    erradas = sorted(d for d in os.listdir(base)
                     if ".errada" in d and os.path.isdir(os.path.join(base, d)))
    for d in erradas:
        tudo_ok &= esperar("incompleta %s" % d, os.path.join(base, d), deve_passar=False)

    # 3. a de referencia
    ref = os.path.join(base, "referencia")
    if os.path.isdir(ref):
        tudo_ok &= esperar("entrega de referencia", ref, deve_passar=True)
    else:
        print("%sX nao achei a pasta referencia/ em %s%s" % (R, base, F))
        tudo_ok = False

    print(("%sTodos os casos como esperado.%s" if tudo_ok
           else "%sAlgum caso nao saiu como esperado (veja acima).%s") % (V if tudo_ok else R, F))
    return 0 if tudo_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
