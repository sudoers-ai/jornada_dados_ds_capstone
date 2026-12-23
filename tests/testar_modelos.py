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

from liga import conferir, contrato  # noqa: E402
from liga.conferir import Conferencia  # noqa: E402

MODELOS = os.path.join(RAIZ, "contrato", "modelo_entrega")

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


def ler_modelo(nome):
    with open(os.path.join(MODELOS, nome), encoding="utf-8") as fh:
        return fh.read()


def casos_da_revisao(base, confere):
    def tenta(nome, caso):
        """confere() para um caso que, com defeito, levantaria uma excecao."""
        try:
            certo = caso()
        except Exception as e:  # noqa: BLE001
            nome, certo = "%s (%s)" % (nome, type(e).__name__), False
        confere(nome, certo)

    pasta = os.path.join(base, "entrega")
    outros = os.path.join(base, "modelos")
    os.makedirs(outros)
    shutil.copytree(MODELOS, pasta)

    def do_arquivo(nome):
        return [e for e in erros(pasta) if e.startswith(nome) or e.startswith("falta %s" % nome)]

    nome = "apresentacao.md"
    modelo = ler_modelo(nome)
    so_titulos = "\n\n".join(
        ["# Apresentacao do estudo de caso",
         "## Decisao: trocar a transportadora que mais atrasa nas entregas do Sudeste",
         "## Evidencia: a taxa de atraso dela e o dobro da media das outras tres transportadoras",
         "### A diferenca se mantem quando se compara a mesma regiao e a mesma categoria",
         "## Recomendacao: renegociar o contrato e acompanhar o indicador todo mes"]) + "\n"
    gravar(pasta, nome, so_titulos)
    tenta("apresentacao escrita so em titulos aprova", lambda: not do_arquivo(nome))
    gravar(pasta, nome, modelo.replace("## ", "### 1. ").upper().lower() + "\n" * 2)
    tenta("modelo so com os titulos renumerados reprova", lambda: any("modelo" in e for e in do_arquivo(nome)))

    cheio = modelo + TEXTO_DA_EQUIPE
    gravar(outros, nome, cheio)
    gravar(pasta, nome, cheio)
    # hoje a conferencia nao le os modelos do disco; se voltar a ler por MODELOS, o caso pega
    conferir.MODELOS = outros
    tenta("preenchido dentro de modelo_entrega/ e copiado aprova", lambda: not do_arquivo(nome))
    os.remove(os.path.join(outros, nome))
    tenta("modelo movido de modelo_entrega/ nao quebra", lambda: not do_arquivo(nome))
    conferir.MODELOS = MODELOS

    def gravar_em(codec, texto):
        with open(os.path.join(pasta, nome), "w", encoding=codec) as fh:
            fh.write(texto)

    for codec in ["cp1252", "utf-16", "utf-8-sig"]:
        gravar_em(codec, modelo)
        tenta("modelo sem preencher em %s reprova" % codec,
              lambda: any("ainda e o modelo" in e for e in do_arquivo(nome)))
    gravar_em("cp1252", cheio + "Decisão tomada.\n")
    tenta("apresentacao preenchida fora de UTF-8 aprova", lambda: not do_arquivo(nome))

    def sem_traceback(arquivo, conteudo):
        gravar(pasta, arquivo, conteudo)
        return Conferencia(pasta).rodar_tudo() == 1

    for n, texto in {n: ler_modelo(n) for n in contrato.ARQUIVOS}.items():
        gravar(pasta, n, texto + TEXTO_DA_EQUIPE)
    bons = {"decisao": "trocar", "indicador": "taxa de atraso", "baseline": 2,
            "metodo": 1, "impacto_estimado": 1, "n": 10, "semente": 42}
    tenta("numeros.json que nao e objeto vira mensagem", lambda: sem_traceback("numeros.json", "7"))
    gravar(pasta, "numeros.json", json.dumps(bons))
    tenta("notebook estragado vira mensagem",
          lambda: sem_traceback("notebooks/01_analise.ipynb", "isto nao e um notebook"))

    # cada etapa da Jornada (make conferir e=N) confere so o entregavel dela
    def parte(n):
        c = Conferencia(pasta, n)
        c.estrutura()
        return c.erros
    gravar(pasta, "model_card.md", ler_modelo("model_card.md"))
    tenta("e=1 nao reprova por causa do entregavel 3", lambda: not parte("1"))
    tenta("e=3 reprova o model card sem preencher", lambda: len(parte("3")) == 1)
    gravar(pasta, "model_card.md", ler_modelo("model_card.md") + TEXTO_DA_EQUIPE)
    gravar(pasta, "numeros.json", json.dumps(bons))
    for n in "1345":
        tenta("e=%s com o entregavel pronto aprova" % n, lambda: Conferencia(pasta, n).rodar_tudo() == 0)
    tenta("e=2 com o notebook estragado reprova", lambda: Conferencia(pasta, "2").rodar_tudo() == 1)
    gravar(pasta, "numeros.json", ler_modelo("numeros.json"))
    tenta("e=4 sem o numeros.json preenchido reprova", lambda: Conferencia(pasta, "4").rodar_tudo() == 1)
    tenta("todo arquivo do contrato tem a sua etapa",
          lambda: set(contrato.ARQUIVOS) == {a for a in conferir.ENTREGAVEIS.values() if a})

    tenta("os modelos de hoje estao em liga/modelos_originais.json",
          lambda: all(ler_modelo(n) in conferir.ORIGINAIS[n] for n in contrato.ARQUIVOS))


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
        casos_da_revisao(os.path.join(tmp, "revisao"), confere)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    if falhas:
        print("%d caso(s) nao bateram." % len(falhas))
        return 1
    print("O modelo copiado nao passa; o texto da equipe passa.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
