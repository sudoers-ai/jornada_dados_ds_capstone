# ==========================================================================
# Liga Sudoers - Capstone de Ciencia de Dados - atalhos
#
#   make ajuda      lista tudo
#
# Todo `make` corresponde a comandos `docker`.
#
# Dois atalhos acompanham o projeto inteiro:
#   make status          onde eu parei?  (os servicos e cada entregavel do contrato)
#   make conferir        a entrega esta completa e roda?  (item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PSQL  := psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers

# o container do Jupyter roda com o seu usuario (a entrega que voce salva fica sua)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_POSTGRES PORTA_JUPYTER

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter psql sql conferir gabarito testar-trilha

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Capstone de Ciencia de Dados (Decision Intelligence)"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  O contrato esta no README.md e em contrato/README.md. A rubrica da banca,"
	@echo "  em contrato/rubrica.md. A equipe trabalha na pasta entrega/."
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe o banco e o JupyterLab, e carrega os dados da Liga na primeira vez
	$(DC) up -d --build
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9861}"
	@echo "  Primeira vez?  Leia o contrato no README.md e rode  make gabarito"
	@echo "  Voltando?      make status mostra o que ja esta entregue"
	@echo ""

carregar:    ## carrega os dados da Liga (args=--limpar apaga e carrega de novo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os servicos e cada entregavel do contrato
	@bash scripts/status.sh

derruba:     ## para os containers (MANTEM os dados e a sua entrega)
	$(DC) down

limpar:      ## para tudo e APAGA o banco (a sua entrega continua na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que a banca ou o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$${PORTA_JUPYTER:-9861}"

psql:        ## abre o psql nos dados da Liga (saia com \q)
	@docker exec -it ds_capstone_postgres $(PSQL)

sql:         ## roda um arquivo .sql no banco (make sql f=caminho.sql)
	@test -n "$(f)" || (echo "uso: make sql f=caminho/do/arquivo.sql" && exit 1)
	@$(NO_JUPYTER) psql -v ON_ERROR_STOP=1 -f $(f)

# ---------------------------------------------------------------- contrato
conferir:    ## a entrega esta completa e roda? confere a pasta entrega/, item por item
	@bash scripts/conferir.sh $(dir)

gabarito:    ## copia os modelos do contrato para entrega/ (o ponto de partida da equipe)
	@$(NO_JUPYTER) python -m liga.gabarito $(args)

testar-trilha: ## (manutencao) roda o conferir contra a entrega vazia, as .errada* e a de referencia; s=PASTA aponta as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/_solucoes
	@if [ -n "$(s)" ]; then mkdir -p saida/_solucoes && cp -r "$(s)"/. saida/_solucoes/; fi
	@$(NO_JUPYTER) python tests/testar_trilha.py $(if $(s),--solucoes saida/_solucoes); r=$$?; rm -rf saida/_solucoes; exit $$r
