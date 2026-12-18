# -*- coding: utf-8 -*-
"""
O contrato da entrega, em forma de manifesto. E a UNICA fonte de verdade do
que o make conferir exige. O README.md e o contrato/README.md descrevem o
mesmo contrato em portugues; o tests/conferir_docs.py garante que combinam.

O conferir checa que a entrega esta COMPLETA e RODA. Nao julga a qualidade:
isso e da banca (contrato/rubrica.md).
"""

# Arquivos de texto exigidos, com as secoes (titulos) que precisam existir.
# A deteccao e por palavra-chave no titulo, sem acento e sem caixa.
ARQUIVOS = {
    "ficha_problema.md": {
        "sobre": "a ficha do problema: a decisao, o indicador e as partes",
        "secoes": ["decisao", "indicador", "partes interessadas", "escopo",
                   "hipoteses", "criterios de sucesso"],
        "min_chars": 400,
    },
    "recomendacao.md": {
        "sobre": "a recomendacao, com impacto, limites e riscos",
        "secoes": ["recomendacao", "impacto esperado", "limitacoes", "riscos"],
        "min_chars": 400,
    },
    "model_card.md": {
        "sobre": "o metodo usado, os dados e os limites (o model card)",
        "secoes": ["metodo", "dados", "limitacoes"],
        "min_chars": 300,
    },
    "apresentacao.md": {
        "sobre": "a narrativa executiva da banca",
        "secoes": ["decisao", "evidencia", "recomendacao"],
        "min_chars": 300,
    },
}

# Pelo menos um notebook na pasta notebooks/.
PASTA_NOTEBOOKS = "notebooks"

# O arquivo que a equipe DECLARA (os numeros que ela afirma na recomendacao).
NUMEROS_DECLARADOS = "numeros.json"
# O arquivo que o notebook GRAVA ao rodar do zero (o que o codigo recalcula).
NUMEROS_PRODUZIDOS = "artefatos/numeros.json"

# As chaves exigidas no numeros.json.
CHAVES_TEXTO = ["decisao", "indicador"]
CHAVES_NUMERO = ["baseline", "metodo", "impacto_estimado", "n", "semente"]

# Tolerancia relativa ao comparar declarado x recalculado (reprodutibilidade).
TOLERANCIA = 1e-6

# As etapas do contrato que contam (para o app e para o make status).
ETAPAS = [
    (1, "Problema e indicador", ["ficha_problema.md"]),
    (2, "Preparacao, analise e baseline", [PASTA_NOTEBOOKS, NUMEROS_DECLARADOS]),
    (3, "Metodo e avaliacao", ["model_card.md"]),
    (4, "Recomendacao e impacto", ["recomendacao.md"]),
    (5, "Apresentacao do estudo de caso", ["apresentacao.md"]),
]
