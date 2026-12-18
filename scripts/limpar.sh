#!/usr/bin/env bash
# ==========================================================================
# make limpar - APAGA os containers e os volumes DESTE projeto e so deles.
# Lista antes o que vai apagar e pede confirmacao.
#
#   make limpar            pergunta antes
#   make limpar SIM=1      sem perguntar (para scripts)
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; N="\033[1m"; F="\033[0m"

projeto=$(docker compose config 2>/dev/null | sed -n 's/^name: *//p' | head -1)
if [ -z "$projeto" ]; then
  echo -e "  ${R}X${F} nao consegui ler o docker-compose.yml. O Docker esta aberto? (make verificar)"; exit 1
fi

containers=$(docker ps -a --filter "label=com.docker.compose.project=$projeto" --format '{{.Names}}' 2>/dev/null | sort)
volumes=""
for v in $(docker compose config --volumes 2>/dev/null | sort); do
  volumes="$volumes $(docker volume ls -q --filter "label=com.docker.compose.project=$projeto" --filter "label=com.docker.compose.volume=$v" 2>/dev/null)"
done
volumes=$(echo $volumes)

echo
if [ -z "$containers$volumes" ]; then
  echo "  Nada para apagar: o ambiente deste repositorio nao existe."; echo; exit 0
fi
echo -e "${N}Vai ser APAGADO (sem volta):${F}"
for c in $containers; do printf "  container  %s\n" "$c"; done
for v in $volumes; do printf "  volume     %s\n" "$v"; done
echo
echo "  A sua entrega continua na pasta entrega/, como voce a salvou."
echo "  So quer encerrar? Use make derruba: ele mantem os dados."
echo

if [ "${SIM:-}" != "1" ]; then
  read -r -p "  Para confirmar, digite APAGAR: " resposta
  if [ "$resposta" != "APAGAR" ]; then echo "  Nada foi apagado."; echo; exit 0; fi
fi
if ! docker compose down -v; then
  echo; echo -e "  ${R}X${F} o Docker nao conseguiu apagar tudo: leia a mensagem acima e rode make limpar de novo."; echo; exit 1
fi
echo; echo -e "  ${V}OK${F} ambiente apagado. Para recomecar: make subir"; echo
