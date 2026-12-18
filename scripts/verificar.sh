#!/usr/bin/env bash
# ==========================================================================
# make verificar - confere o ambiente ANTES de subir: Docker, Compose v2,
# as portas e a memoria disponivel. Nao cria nada.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; A="\033[93m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
[ -f .env ] && set -a && . ./.env && set +a
PP="${PORTA_POSTGRES:-9860}"; PJ="${PORTA_JUPYTER:-9861}"
ok=1

echo; echo -e "${N}Conferindo o ambiente${F}"; echo

if docker info >/dev/null 2>&1; then
  echo -e "  ${V}OK${F} Docker respondendo ($(docker version -f '{{.Server.Version}}' 2>/dev/null))"
else
  echo -e "  ${R}X${F} Docker nao esta respondendo. Abra o Docker e tente de novo."; ok=0
fi

if docker compose version >/dev/null 2>&1; then
  echo -e "  ${V}OK${F} Docker Compose v2 ($(docker compose version --short 2>/dev/null))"
else
  echo -e "  ${R}X${F} falta o Docker Compose v2 (o comando 'docker compose')"; ok=0
fi

porta_livre() {
  local p="$1" nome="$2"
  if command -v ss >/dev/null 2>&1 && ss -ltn 2>/dev/null | grep -q ":$p "; then
    echo -e "  ${A}!${F} porta $p ocupada ($nome). Troque no arquivo .env e rode de novo."; ok=0
  else
    echo -e "  ${V}OK${F} porta $p livre ($nome)"
  fi
}
porta_livre "$PP" "PostgreSQL (os dados da Liga)"
porta_livre "$PJ" "JupyterLab"

mem=$(free -g 2>/dev/null | awk '/^Mem:/{print $7}')
if [ -n "${mem:-}" ]; then
  if [ "$mem" -ge 2 ]; then echo -e "  ${V}OK${F} memoria disponivel para o Docker: ${mem} GB"
  else echo -e "  ${A}!${F} pouca memoria disponivel: ${mem} GB (o ideal e 2 GB ou mais)"; fi
fi

echo
if [ "$ok" = 1 ]; then echo -e "${V}Tudo certo. Proximo passo: make subir${F}"
else echo -e "${R}Resolva os itens marcados e rode make verificar de novo.${F}"; exit 1; fi
echo
