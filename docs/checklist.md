# ✅ Checklist da equipe

> ⬅️ [README principal](../README.md)

Use este checklist para não se perder. Marque cada item **somente depois de ver
a evidência**. `make status` mostra o que já está na pasta, e `make conferir`
confere, item por item, que a entrega está completa e roda.

### 0) Ambiente

* [ ] **Windows:** segui o guia [Preparando o Windows](./windows.md) e estou no terminal do Ubuntu (WSL)
* [ ] Docker e Docker Compose v2 instalados
* [ ] `make --version` mostra a versão do `make`
* [ ] `make verificar` terminou com **Tudo certo**
* [ ] `make subir` terminou com **Tudo no ar** e carregou os pedidos da Liga
* [ ] `make status` mostra **2 de 2 prontos**
* [ ] http://localhost:9861 abre o JupyterLab na pasta `entrega`
* [ ] `make gabarito` copiou os modelos para `entrega/`

### 1) Problema e indicador

* [ ] A equipe escolheu **uma** decisão real da Liga
* [ ] `ficha_problema.md` tem Decisão, Indicador, Partes interessadas, Escopo, Hipóteses e Critérios de sucesso
* [ ] O indicador é calculável a partir de `analytics.pedidos`

### 2) Preparação, análise e baseline

* [ ] O notebook lê `analytics.pedidos` e faz a análise exploratória
* [ ] O **baseline** está calculado e honesto
* [ ] O notebook grava `artefatos/numeros.json`
* [ ] `numeros.json` tem `decisao`, `indicador`, `baseline`, `metodo`, `impacto_estimado`, `n` e `semente`

### 3) Método e avaliação

* [ ] `model_card.md` descreve o Método, os Dados e as Limitações
* [ ] A avaliação usa a régua certa; discutimos causalidade

### 4) Recomendação e impacto

* [ ] `recomendacao.md` tem Recomendação, Impacto esperado, Limitações e Riscos
* [ ] Os números da recomendação são os mesmos do `numeros.json`

### 5) Apresentação

* [ ] `apresentacao.md` tem Decisão, Evidência e Recomendação
* [ ] Ensaiamos a defesa e a resposta a uma mudança de premissa

### 6) Fechar o contrato

* [ ] `make conferir` terminou com **Entrega completa e reprodutível**
* [ ] Salvamos tudo (`Ctrl + S`) e rodamos `make derruba`

### 7) Chamados do dia a dia (treino)

Depois do contrato, os chamados do dia a dia treinam os erros de análise mais
comuns. A conferência confere os **números**; a recomendação vai ao Cogno.

* [ ] `make cenarios` lista os chamados
* [ ] `make cenario c=j1`, conserto o `chamados/j1.py` e `make conferir c=j1`: resolvido
* [ ] `make conferir c=j2` e `make conferir c=j3`: resolvidos (Júnior)
* [ ] `p1`, `p2` e `p3` resolvidos (Pleno)
* [ ] `s1`, `s2` e `s3` resolvidos (Sênior)
