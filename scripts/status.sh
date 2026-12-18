#!/usr/bin/env bash
# ==========================================================================
# make status - "onde eu parei?"
#
# Mostra os servicos e, para cada entregavel do contrato, se ja esta na pasta
# entrega/. Nao mexe no seu trabalho. O detalhe (completa e roda?): make conferir
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}X${F} O Docker nao esta respondendo. Ele esta aberto? (make verificar)"; echo; exit 1
fi

echo
prontos=0; criados=0; linha=""
for s in $SERVICOS; do
  case "$(saude "$s")" in
    healthy)  prontos=$((prontos + 1)); criados=$((criados + 1)); bola="${V}*${F}" ;;
    starting) criados=$((criados + 1)); bola="${A}*${F}" ;;
    ausente)  bola="${C}o${F}" ;;
    *)        criados=$((criados + 1)); bola="${R}*${F}" ;;
  esac
  linha="$linha${linha:+   }$bola $s"
done

if [ "$criados" = 0 ]; then
  echo -e "  ${N}servicos${F}  ${C}nenhum no ar${F}"
  echo
  echo -e "  Suba o ambiente com ${N}make subir${F} (a sua entrega fica guardada entre uma aula e outra)."
  echo; exit 0
fi

echo -e "  ${N}servicos${F}  $prontos de 2 prontos"
echo -e "   $linha"
echo

if [ "$(saude postgres)" != healthy ] || [ "$(saude jupyter)" != healthy ]; then
  echo -e "  ${A}Os dois servicos precisam estar prontos para ler a entrega.${F}"
  echo; exit 0
fi

no_jupyter python -m liga.progresso

echo
no_jupyter python -m liga.cenarios listar
