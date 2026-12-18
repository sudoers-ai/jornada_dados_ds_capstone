#!/usr/bin/env bash
# ==========================================================================
# Constroi a base de analise do capstone (a tabela analytics.pedidos) a partir
# do MOMENTO congelado da Liga, ja carregado no banco (schemas public e liga).
#
#   bash carga/carregar.sh            constroi (se ainda nao estiver pronta)
#   bash carga/carregar.sh --limpar   refaz analytics.pedidos do zero
#
# A extensao gerador/extensao_ds_capstone.py SO LE o momento e acrescenta as
# colunas de logistica/marketing; nunca altera uma linha do momento.
# Roda dentro do container jupyter (o make carregar cuida disso).
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; F="\033[0m"
export PGHOST="${PGHOST:-postgres}" PGUSER=sudoers PGPASSWORD=password PGDATABASE=liga_sudoers
DB="psql -v ON_ERROR_STOP=1 -tAq"

ja=$($DB -c "SELECT to_regclass('analytics.pedidos') IS NOT NULL AND (SELECT count(*) FROM analytics.pedidos) > 0" 2>/dev/null || echo f)
if [ "${1:-}" != "--limpar" ] && [ "$ja" = "t" ]; then
  echo -e "${V}OK A base da Liga ja esta pronta.${F} Nada foi alterado."
  echo "   Para refazer analytics.pedidos: make carregar args=--limpar"
  exit 0
fi

echo "Construindo analytics.pedidos a partir do momento congelado (leva alguns segundos)..."
python gerador/extensao_ds_capstone.py
echo
psql -v ON_ERROR_STOP=1 -c "SELECT count(*) AS pedidos, count(DISTINCT cliente_id) AS clientes,
       min(dt_pedido) AS de, max(dt_pedido) AS ate,
       round(avg(atrasado::int)*100,1) AS pct_atraso FROM analytics.pedidos;"
echo -e "${V}OK Base da Liga pronta (analytics.pedidos).${F}"
