#!/usr/bin/env bash
# ==========================================================================
# Carrega os dados da Liga que o capstone usa (a tabela analytics.pedidos).
#
#   bash carga/carregar.sh            carrega (se ainda nao estiver carregado)
#   bash carga/carregar.sh --limpar   apaga e carrega de novo
#
# Roda dentro do container jupyter (o make carregar cuida disso).
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; F="\033[0m"
export PGHOST="${PGHOST:-postgres}" PGUSER=sudoers PGPASSWORD=password PGDATABASE=liga_sudoers
DB="psql -v ON_ERROR_STOP=1 -tAq"

ja=$($DB -c "SELECT to_regclass('analytics.pedidos') IS NOT NULL AND (SELECT count(*) FROM analytics.pedidos) > 0" 2>/dev/null || echo f)
if [ "${1:-}" != "--limpar" ] && [ "$ja" = "t" ]; then
  echo -e "${V}OK Os dados da Liga ja estao carregados.${F} Nada foi alterado."
  echo "   Para apagar e carregar de novo: make carregar args=--limpar"
  exit 0
fi

echo "Gerando os dados da Liga (semente fixa 42, leva alguns segundos)..."
python carga/gerar_dados.py
echo
psql -v ON_ERROR_STOP=1 -c "SELECT count(*) AS pedidos, count(DISTINCT cliente_id) AS clientes,
       min(dt_pedido) AS de, max(dt_pedido) AS ate,
       round(avg(atrasado::int)*100,1) AS pct_atraso FROM analytics.pedidos;"
echo -e "${V}OK Dados da Liga carregados.${F}"
