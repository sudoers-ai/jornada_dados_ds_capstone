#!/usr/bin/env bash
# ==========================================================================
# make diagnostico - junta o estado do ambiente num relatorio so, para colar
# no chat quando pedir ajuda. So LE: nao altera nada.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
echo "===== diagnostico jornada_dados_ds_capstone ====="
echo "data: $(date -u +%FT%TZ)"
echo "docker: $(docker version -f '{{.Server.Version}}' 2>/dev/null || echo 'nao responde')"
echo "compose: $(docker compose version --short 2>/dev/null)"
echo "--- servicos ---"
for s in $SERVICOS; do printf "  %-10s %s\n" "$s" "$(saude "$s")"; done
echo "--- entrega/ ---"
ls -1 entrega 2>/dev/null || echo "  (vazia)"
echo "--- conferir ---"
bash scripts/conferir.sh 2>&1 | sed 's/^/  /'
echo "===== fim ====="
