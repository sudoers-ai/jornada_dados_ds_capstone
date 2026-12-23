# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` corresponde a comandos `docker`. Lista rápida: `make ajuda`.

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, portas (9860/9861) e memória, antes de subir |
| `make subir` | sobe o banco e o JupyterLab, e carrega os dados da Liga na primeira vez |
| `make carregar` | recarrega os dados (`args=--limpar` apaga e carrega de novo) |
| `make status` | os serviços e cada entregável do contrato na pasta `entrega/` |
| `make conferir` | a entrega está completa e roda? item por item (`e=1` a `e=5` confere só um entregável; `dir=CAMINHO` confere outra pasta) |
| `make gabarito` | copia os modelos do contrato para `entrega/` (`args=--forcar` sobrescreve) |
| `make jupyter` | mostra o endereço do JupyterLab |
| `make psql` | abre o `psql` nos dados da Liga |
| `make sql f=a.sql` | roda um arquivo `.sql` no banco |
| `make derruba` | para os containers, MANTENDO os dados e a entrega |
| `make consertar` | recria os containers sem apagar os dados |
| `make limpar` | para tudo e APAGA o banco (a entrega continua na pasta) |
| `make logs s=jupyter` | segue os logs de um serviço |
| `make diagnostico` | relatório do ambiente para colar no chat |
| `make testar-trilha` | (manutenção) roda o `conferir` contra a entrega vazia, as incompletas e a de referência |
