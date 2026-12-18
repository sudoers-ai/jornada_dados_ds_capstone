# -*- coding: utf-8 -*-
"""
Confere se a documentacao e o contrato dizem a MESMA coisa que o codigo.

Ferramenta de quem MANTEM o repositorio. Roda sem banco e sem Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo e toda imagem citada nos .md existe;
  2. todo `make <alvo>` citado nos .md existe no Makefile;
  3. todo arquivo exigido pelo contrato (liga/contrato.py) e citado no
     contrato/README.md, e toda chave do numeros.json tambem;
  4. as portas (9860/9861) e os nomes de container batem entre README,
     docker-compose.yml e os scripts.
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "node_modules", ".ipynb_checkpoints", "artefatos"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def mds():
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(".md"):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


# 1. links e imagens
n_links = 0
for arq in mds():
    texto = ler(arq)
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2. comandos make
# os alvos de familia/momento (instalar, atualizar, restaurar-momento...) vem
# da peca comum liga.mk, incluida pelo Makefile: conte os dois.
_mk = ler("Makefile") + ("\n" + ler("liga.mk") if os.path.exists(os.path.join(RAIZ, "liga.mk")) else "")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _mk, re.M))
n_make = 0
for arq in mds():
    for alvo in re.findall(r"\bmake ([a-z][a-z0-9_-]*)", ler(arq)):
        if alvo in ("command", "git", "install"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: `make %s` nao existe no Makefile" % (arq, alvo))

# 3. o contrato (codigo) x contrato/README.md
contrato_py = ler(os.path.join("liga", "contrato.py"))
arquivos = re.findall(r'^\s*"([\w.]+\.md)":', contrato_py, re.M)
chaves = re.findall(r'CHAVES_\w+ = \[([^\]]*)\]', contrato_py)
chaves = re.findall(r'"(\w+)"', " ".join(chaves))
contrato_md = ler(os.path.join("contrato", "README.md"))
for a in arquivos:
    if a not in contrato_md:
        erros.append("contrato/README.md: nao cita o arquivo exigido %s" % a)
for k in chaves:
    if k not in contrato_md:
        erros.append("contrato/README.md: nao cita a chave do numeros.json '%s'" % k)

# 4. portas e containers
compose = ler("docker-compose.yml")
readme = ler("README.md")
for porta in ("9860", "9861"):
    if porta not in compose:
        erros.append("docker-compose.yml: nao usa a porta esperada %s" % porta)
    if porta not in readme:
        erros.append("README.md: nao cita a porta %s" % porta)
for cont in ("ds_capstone_postgres", "ds_capstone_jupyter"):
    if cont not in compose:
        erros.append("docker-compose.yml: falta o container %s" % cont)
    if cont not in ler(os.path.join("scripts", "esperar.sh")):
        erros.append("scripts/esperar.sh: falta o container %s" % cont)

print("links: %d   comandos make: %d   arquivos do contrato: %d   chaves: %d"
      % (n_links, n_make, len(arquivos), len(chaves)))
if erros:
    for e in erros:
        print("%sX%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%sDocumentacao e contrato consistentes.%s" % (V, F))
