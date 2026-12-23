# -*- coding: utf-8 -*-
"""
make conferir - "a entrega esta completa e roda?"

Confere a pasta entrega/ (ou outra, com dir=CAMINHO) item por item:
  1. os arquivos de texto exigidos existem, estao preenchidos e tem as secoes;
  2. ha pelo menos um notebook em notebooks/;
  3. o numeros.json declara as chaves exigidas;
  4. os notebooks rodam do ZERO, sem erro, e gravam artefatos/numeros.json;
  5. os numeros que a equipe declarou BATEM com o que o codigo recalculou.

NAO julga a qualidade (se a decisao e boa, se o impacto convence): isso e da
banca, pela rubrica (contrato/rubrica.md). Cada X diz o que resolve.

    python -m liga.conferir [pasta] [entregavel, de 1 a 5]
"""
import glob
import json
import os
import re
import sys
import unicodedata

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

from liga import contrato
from liga.banco import RAIZ, V, A, R, C, N, F


def _sem_acento(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


# o texto de cada modelo em cada versao publicada. A conferencia compara com ele, e nao com o
# disco: a equipe pode preencher ou mover os arquivos de contrato/modelo_entrega/.
# Mudou um modelo? acrescente a versao nova (tests/testar_modelos.py avisa).
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "modelos_originais.json"),
          encoding="utf-8") as _fh:
    ORIGINAIS = json.load(_fh)

# a marca do titulo e a numeracao dele ("## 1. Decisao") nao sao texto da equipe
MARCA_DE_TITULO = re.compile(r"^#+\s*(\d+[.)]\s*)?")


def _ler_texto(arquivo):
    """O texto do arquivo. Quem salvou no Windows em ANSI ou UTF-16 preencheu do mesmo jeito."""
    with open(arquivo, "rb") as fh:
        dados = fh.read()
    if dados[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return dados.decode("utf-16", "replace")
    try:
        return dados.decode("utf-8-sig")
    except UnicodeDecodeError:
        return dados.decode("cp1252", "replace")


def _miolo(texto):
    """As linhas de conteudo de um .md, sem comentarios. Titulos e citacoes contam: os que o
    modelo ja traz se anulam na comparacao com ele."""
    texto = re.sub(r"<!--.*?-->", "", texto, flags=re.S)
    linhas = [_sem_acento(MARCA_DE_TITULO.sub("", " ".join(l.split()))) for l in texto.splitlines()]
    return [l for l in linhas if l]


def _sem_preencher(texto, nome):
    """True quando o arquivo nao tem uma linha sequer que o modelo ja nao trouxesse."""
    return not set(_miolo(texto)) - {l for o in ORIGINAIS[nome] for l in _miolo(o)}


def _titulos(texto):
    return [_sem_acento(l.lstrip("#").strip()) for l in texto.splitlines() if l.lstrip().startswith("#")]


# o entregavel de cada etapa (a tabela de contrato/README.md); o 2 e o notebook com o numeros.json
ENTREGAVEIS = {"1": "ficha_problema.md", "2": None, "3": "model_card.md", "4": "recomendacao.md", "5": "apresentacao.md"}


class Conferencia:
    def __init__(self, pasta, parte=""):
        self.pasta = pasta if os.path.isabs(pasta) else os.path.join(RAIZ, pasta)
        self.parte = parte
        self.erros = []
        self.ok = []

    def _ok(self, msg):
        self.ok.append(msg)
        print("  %sOK%s %s" % (V, F, msg))

    def _erro(self, msg):
        self.erros.append(msg)
        print("  %sX%s  %s" % (R, F, msg))

    def _ler(self, rel):
        return _ler_texto(os.path.join(self.pasta, rel))

    # 1, 2, 3 - arquivos, notebooks e chaves do numeros.json
    def estrutura(self):
        for nome, reg in contrato.ARQUIVOS.items():
            if self.parte and nome != ENTREGAVEIS[self.parte]:
                continue
            caminho = os.path.join(self.pasta, nome)
            if not os.path.exists(caminho):
                self._erro("falta %s (%s). Comece pelo modelo: contrato/modelo_entrega/%s" % (nome, reg["sobre"], nome))
                continue
            texto = self._ler(nome)
            if len(texto.strip()) < reg["min_chars"]:
                self._erro("%s esta quase vazio (%d caracteres; o contrato pede ao menos %d)" % (nome, len(texto.strip()), reg["min_chars"]))
                continue
            titulos = " | ".join(_titulos(texto))
            faltam = [s for s in reg["secoes"] if _sem_acento(s) not in titulos]
            if faltam:
                self._erro("%s nao tem a(s) secao(oes): %s (use um titulo ## com esse nome)" % (nome, ", ".join(faltam)))
            elif _sem_preencher(texto, nome):
                self._erro("%s ainda e o modelo, sem preencher: escreva o texto da equipe no lugar dos lembretes em italico" % nome)
            else:
                self._ok("%s preenchido, com as %d secoes exigidas" % (nome, len(reg["secoes"])))

        if self.parte and self.parte != "2":
            return []
        nbs = sorted(glob.glob(os.path.join(self.pasta, contrato.PASTA_NOTEBOOKS, "*.ipynb")))
        if not nbs:
            self._erro("nenhum notebook em %s/ (a analise que gera os numeros roda num notebook)" % contrato.PASTA_NOTEBOOKS)
        else:
            self._ok("%d notebook(s) em %s/" % (len(nbs), contrato.PASTA_NOTEBOOKS))
        return nbs

    def declarados(self):
        caminho = os.path.join(self.pasta, contrato.NUMEROS_DECLARADOS)
        if not os.path.exists(caminho):
            self._erro("falta %s (os numeros que a equipe afirma na recomendacao)" % contrato.NUMEROS_DECLARADOS)
            return None
        try:
            dados = json.loads(self._ler(contrato.NUMEROS_DECLARADOS))
        except json.JSONDecodeError as e:
            self._erro("%s nao e um JSON valido: %s" % (contrato.NUMEROS_DECLARADOS, e))
            return None
        if not isinstance(dados, dict):
            dados = {}
        faltam = [k for k in (contrato.CHAVES_TEXTO + contrato.CHAVES_NUMERO) if k not in dados]
        if faltam:
            self._erro("%s nao tem a(s) chave(s): %s" % (contrato.NUMEROS_DECLARADOS, ", ".join(faltam)))
            return None
        sem_texto = [k for k in contrato.CHAVES_TEXTO
                     if not str(dados.get(k) or "").strip() or str(dados.get(k)).strip().startswith("PREENCHA")]
        if sem_texto:
            self._erro("em %s, a(s) chave(s) %s ainda esta(o) sem o texto da equipe (troque o PREENCHA)"
                       % (contrato.NUMEROS_DECLARADOS, ", ".join(sem_texto)))
        nao_num = [k for k in contrato.CHAVES_NUMERO if not isinstance(dados.get(k), (int, float))]
        if nao_num:
            self._erro("em %s, a(s) chave(s) %s precisa(m) ser numero" % (contrato.NUMEROS_DECLARADOS, ", ".join(nao_num)))
        if sem_texto or nao_num:
            return None
        self._ok("%s declara as chaves exigidas (%s)" % (contrato.NUMEROS_DECLARADOS, ", ".join(contrato.CHAVES_NUMERO)))
        return dados

    # 4 - os notebooks rodam do zero
    def rodar(self, nbs):
        art = os.path.join(self.pasta, contrato.NUMEROS_PRODUZIDOS)
        if os.path.exists(art):
            os.remove(art)
        ep = ExecutePreprocessor(timeout=600, kernel_name="python3")
        for caminho in nbs:
            try:
                nb = nbformat.read(caminho, as_version=4)
                ep.preprocess(nb, {"metadata": {"path": self.pasta}})
            except Exception as e:  # noqa: BLE001
                self._erro("o notebook %s quebrou ao rodar do zero:\n      %s"
                           % (os.path.basename(caminho), str(e).strip().splitlines()[-1][:300]))
                return False
        self._ok("os notebooks rodaram do zero, sem erro")
        return True

    # 5 - os numeros batem
    def bater(self, declarados):
        art = os.path.join(self.pasta, contrato.NUMEROS_PRODUZIDOS)
        if not os.path.exists(art):
            self._erro("os notebooks rodaram mas nao gravaram %s. O notebook precisa gravar as chaves %s nesse arquivo."
                       % (contrato.NUMEROS_PRODUZIDOS, ", ".join(contrato.CHAVES_NUMERO)))
            return
        try:
            prod = json.loads(_ler_texto(art))
        except json.JSONDecodeError as e:
            self._erro("%s (gerado pelo notebook) nao e um JSON valido: %s" % (contrato.NUMEROS_PRODUZIDOS, e))
            return
        if not isinstance(prod, dict):
            prod = {}
        divergentes = []
        for k in contrato.CHAVES_NUMERO:
            d, p = declarados.get(k), prod.get(k)
            if not isinstance(p, (int, float)):
                divergentes.append("%s: o notebook nao gravou um numero" % k)
            elif abs(d - p) > contrato.TOLERANCIA * max(1.0, abs(d)):
                divergentes.append("%s: voce declarou %s, o notebook recalculou %s" % (k, d, p))
        if divergentes:
            self._erro("os numeros do numeros.json NAO batem com o que o notebook recalcula:")
            for d in divergentes:
                print("        - %s" % d)
            print("      %sRefaca a conta no notebook e copie os numeros certos para %s.%s"
                  % (C, contrato.NUMEROS_DECLARADOS, F))
        else:
            self._ok("os numeros declarados batem com os que o notebook recalculou (reprodutivel)")

    def rodar_tudo(self):
        try:
            return self._tudo()
        except Exception as e:  # noqa: BLE001  -- a equipe le o motivo, nunca um traceback
            motivo = (str(e).strip() or type(e).__name__).splitlines()[0]
            self._erro("nao deu para terminar a conferencia; revise os arquivos da entrega (%s: %s)"
                       % (type(e).__name__, motivo))
            return 1

    def _tudo(self):
        print()
        qual = "o entregável %s da entrega" % self.parte if self.parte else "a entrega"
        print("%sConferindo %s em %s%s" % (N, qual, os.path.relpath(self.pasta, RAIZ), F))
        print()
        nbs = self.estrutura()
        # os numeros sao do entregavel 2, e a recomendacao (4) os afirma
        declarados = self.declarados() if self.parte in ("", "2", "4") else None
        if self.parte == "4" and declarados is None:
            print("      %sA recomendação usa os números do entregável 2. Faça-o antes: make conferir e=2%s" % (C, F))
        if nbs and declarados is not None:
            if self.rodar(nbs):
                self.bater(declarados)
        print()
        if self.erros:
            print("%s%d item(ns) a resolver.%s O texto de cada X diz como. A rubrica da banca: contrato/rubrica.md"
                  % (R, len(self.erros), F))
            return 1
        if self.parte == "4":
            print("Quem confere se os números batem com o notebook é o entregável 2: make conferir e=2")
        if self.parte:
            print("%sEntregável %s conferido.%s Para conferir a entrega inteira: make conferir" % (V, self.parte, F))
            return 0
        print("%sEntrega completa e reprodutivel.%s O conferir nao julga a qualidade: a nota e da banca (contrato/rubrica.md)." % (V, F))
        return 0


def main():
    pasta = (sys.argv[1] if len(sys.argv) > 1 else "") or "entrega"
    parte = (sys.argv[2] if len(sys.argv) > 2 else "").strip()
    if parte and parte not in ENTREGAVEIS:
        print("%s❌ o entregável %s não existe: use e=1 a e=%d%s" % (R, parte, len(ENTREGAVEIS), F))
        return 2
    return Conferencia(pasta, parte).rodar_tudo()


if __name__ == "__main__":
    raise SystemExit(main())
