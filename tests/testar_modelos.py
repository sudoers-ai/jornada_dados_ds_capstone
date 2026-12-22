# -*- coding: utf-8 -*-
"""
Prova de que copiar o modelo nao conta como entregar (ferramenta de quem MANTEM).

Roda no container do JupyterLab, com o ambiente no ar. Monta entregas numa
pasta temporaria (a entrega da equipe nao e tocada):
  - os modelos do make gabarito, sem preencher: reprovam;
  - os mesmos com os lembretes apagados e nada escrito: reprovam;
  - os mesmos com texto da equipe: aprovam.
"""
import json
import os
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import contrato  # noqa: E402
from liga.conferir import Conferencia, MODELOS  # noqa: E402

TEXTO_DA_EQUIPE = "\nTexto da equipe: a troca de transportadora reduz o atraso e encarece o frete.\n"


def erros(pasta):
    """Os itens reprovados na estrutura e no numeros.json (sem rodar o notebook)."""
    c = Conferencia(pasta)
    c.estrutura()
    c.declarados()
    return c.erros


def gravar(pasta, nome, texto):
    with open(os.path.join(pasta, nome), "w", encoding="utf-8") as fh:
        fh.write(texto)


def main():
    falhas = []

    def confere(nome, certo):
        print("%s  %s" % ("OK" if certo else "FALHA", nome))
        if not certo:
            falhas.append(nome)

    tmp = tempfile.mkdtemp()
    pasta = os.path.join(tmp, "entrega")
    try:
        shutil.copytree(MODELOS, pasta)
        saida = erros(pasta)
        for nome in list(contrato.ARQUIVOS) + [contrato.NUMEROS_DECLARADOS]:
            confere("modelo sem preencher reprova: %s" % nome, any(nome in e for e in saida))
        confere("o PREENCHA do numeros.json reprova", any("PREENCHA" in e for e in saida))

        modelos = {}
        for nome in contrato.ARQUIVOS:
            with open(os.path.join(MODELOS, nome), encoding="utf-8") as fh:
                modelos[nome] = fh.read()
            so_titulos = [l for l in modelos[nome].splitlines() if l.startswith("#")]
            gravar(pasta, nome, "\n\n".join(so_titulos) + "\n" * 500 + "<!-- %s -->" % ("x" * 500))
        saida = erros(pasta)
        confere("so os titulos reprovam", all(any(nome in e for e in saida) for nome in contrato.ARQUIVOS))

        for nome, texto in modelos.items():
            gravar(pasta, nome, texto + TEXTO_DA_EQUIPE)
        gravar(pasta, contrato.NUMEROS_DECLARADOS, json.dumps(
            {"decisao": "trocar", "indicador": "taxa de atraso", "baseline": 2,
             "metodo": 1, "impacto_estimado": 1, "n": 10, "semente": 42}))
        sobra = erros(pasta)
        confere("texto da equipe aprova%s" % (": " + "; ".join(sobra) if sobra else ""), not sobra)

        for nome, texto in modelos.items():
            gravar(pasta, nome, texto + "\n> " + TEXTO_DA_EQUIPE.strip() + "\n")
        sobra = erros(pasta)
        confere("texto so em citacao aprova%s" % (": " + "; ".join(sobra) if sobra else ""), not sobra)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if falhas:
        print("%d caso(s) nao bateram." % len(falhas))
        return 1
    print("O modelo copiado nao passa; o texto da equipe passa.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
