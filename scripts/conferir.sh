#!/usr/bin/env bash
# ==========================================================================
# make conferir - "a entrega esta completa e roda?"
#
# Confere a pasta entrega/ item por item: os arquivos e artefatos exigidos
# pelo contrato, se os notebooks rodam do zero e se os numeros que a equipe
# afirmou batem com o que o codigo recalcula. NAO julga a qualidade: isso e
# da banca (contrato/rubrica.md).
#
#   make conferir              confere a pasta entrega/
#   make conferir e=1          confere so o entregavel 1 (1 a 5, como na tabela do contrato)
#   make conferir dir=CAMINHO  confere outra pasta (manutencao)
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
exigir_no_ar || exit 1
no_jupyter python -m liga.conferir "${1:-entrega}" "${2:-}"
