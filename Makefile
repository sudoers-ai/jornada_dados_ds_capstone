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

# Familia de imagens (2027.1) e momento de dados. Fonte da verdade: liga.versao.
# A peca comum liga.mk cuida do .liga.lock e dos alvos de familia/momento:
# instalar, atualizar, restaurar-momento, conferir-momento, liga-momento-instalado.
# Ganchos (antes do include): o banco e o postgres; o nome do momento fica em
# liga.momento (gravado pela carga do momento) e a conferencia roda no jupyter.
LIGA_SERVICO_BANCO := postgres
LIGA_SERVICO_DADOS := liga-dados
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_USER       := sudoers
LIGA_DB_NAME       := liga_sudoers
LIGA_CMD_MOMENTO   := $(DC) exec -T postgres psql -tAqX -U sudoers -d liga_sudoers -c "SELECT nome FROM liga.momento LIMIT 1"
LIGA_CMD_CONFERIR  := $(DC) exec -T jupyter python scripts/conferir_momento.py
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter psql sql rodar conferir gabarito testar-trilha \
        cenario dica cenarios testar-cenarios \
        instalar atualizar restaurar-momento conferir-momento liga-momento-instalado \
        testar-docs testar-sem-solucao testar-com-solucao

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
	@echo "  Chamados do dia a dia (depois do contrato): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso       ## sobe o banco e o JupyterLab, e prepara a base da Liga na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9861}"
	@echo "  Primeira vez?  Leia o contrato no README.md e rode  make gabarito"
	@echo "  Voltando?      make status mostra o que ja esta entregue"
	@echo ""

carregar:    ## (re)constroi analytics.pedidos a partir do momento (args=--limpar refaz)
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

rodar:       ## roda um arquivo .py no container (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -c "import runpy, sys; sys.argv = ['$(f)']; runpy.run_path('$(f)', run_name='__main__')"

# ---------------------------------------------------------------- contrato
conferir:    ## a entrega, um entregável (make conferir e=1) ou um chamado (make conferir c=j1)
	@if [ -n "$(c)" ]; then bash scripts/cenario.sh conferir "$(c)"; else bash scripts/conferir.sh "$(dir)" "$(e)"; fi

gabarito:    ## copia os modelos do contrato para entrega/ (o ponto de partida da equipe)
	@$(NO_JUPYTER) python -m liga.gabarito $(args)

testar-trilha: ## (manutencao) roda o conferir contra a entrega vazia, as .errada* e a de referencia; s=PASTA aponta as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/_solucoes
	@if [ -n "$(s)" ]; then mkdir -p saida/_solucoes && cp -r "$(s)"/. saida/_solucoes/; fi
	@$(NO_JUPYTER) python tests/testar_trilha.py $(if $(s),--solucoes saida/_solucoes); r=$$?; rm -rf saida/_solucoes; exit $$r

# ---------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# ------------------------------------------------- familia de imagens / provas (unificacao)
testar-docs: ## (manutencao) confere os docs e a familia de imagens
	@python3 tests/conferir_docs.py
	@if [ -f checar_familia.py ]; then python3 checar_familia.py; else echo "  (checar_familia.py pendente: copie de comum/ com copiar_familia.sh)"; fi
	@python3 tests/test_recusa.py
	@$(MAKE) --no-print-directory conferir-videos

# Guarda: a prova publica apaga e refaz o seu trabalho (chamados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar subir ## (prova publica) a entrega vazia e os chamados reprovam, e os docs batem
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_trilha.py
	@$(NO_JUPYTER) python tests/testar_modelos.py
	@$(MAKE) --no-print-directory testar-cenarios
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES: referencia e solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=caminho/das/solucoes" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory testar-trilha s="$(SOLUCOES)"
	@$(MAKE) --no-print-directory testar-cenarios s="$(SOLUCOES)/cenarios"
