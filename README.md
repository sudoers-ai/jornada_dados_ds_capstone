# 🎓 Liga Sudoers — Capstone de Ciência de Dados

> 🗺️ **Na Jornada, este curso é «A decisão que você vai defender».** Você assume o contrato de ponta a ponta: da ficha do problema ao método, à recomendação e à apresentação.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_capstone) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**, Módulo 4. Este é o **projeto final** do MBA de
> Data Science: *Decision Intelligence & AI Analytics Product*. A equipe pega
> uma decisão real da Liga e entrega a **recomendação**, com o impacto esperado.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só
> precisa de Docker e `make`.

Vocês já são a equipe sênior de dados da Liga Sudoers. Desta vez não é uma hora
avulsa nem um chamado: é um **contrato fechado**. A diretoria precisa decidir
algo concreto — trocar uma transportadora, mudar a regra de frete, lançar uma
campanha — e quer uma recomendação **defensável**, com número, impacto e risco.

Não há trilha guiada nem gabarito de respostas. Há um **contrato** (o que
entregar), uma **conferência automática** (que verifica se a entrega está
completa e roda) e uma **banca** (que dá a nota pela rubrica).

---

## 📋 O contrato, em uma página

A equipe escolhe **uma decisão** da Liga e entrega, na pasta `entrega/`:

| # | Entregável | Arquivo | O que é |
|---|---|---|---|
| 1 | **Ficha do problema** | `ficha_problema.md` | a decisão, o indicador, as partes interessadas, o escopo, as hipóteses e os critérios de sucesso |
| 2 | **Análise e baseline** | `notebooks/*.ipynb` + `numeros.json` | o notebook que lê os dados, calcula o baseline e aplica o método, e os números que a equipe afirma |
| 3 | **Método e model card** | `model_card.md` | o método escolhido (análise, experimento ou modelo), os dados e os limites |
| 4 | **Recomendação e impacto** | `recomendacao.md` | o que a Liga deve fazer, o impacto esperado, as limitações e os riscos |
| 5 | **Apresentação** | `apresentacao.md` | a narrativa executiva para a banca |

Os **critérios de aceite** (o que o `make conferir` exige) e a **rubrica da
banca** (a nota) estão logo abaixo e, em detalhe, em
[contrato/README.md](./contrato/README.md) e [contrato/rubrica.md](./contrato/rubrica.md).

> **Duas regras da Jornada.** A conferência **nunca** passa só por subir o
> ambiente: ela exige o que a equipe de fato fez. E os dados saem **iguais em
> qualquer máquina** (semente fixa 42, versões fixas), para a conferência ser a
> mesma para todos.

---

## 🧭 Como funciona

```
  A EQUIPE CONSTRÓI            O REPOSITÓRIO CONFERE              A BANCA DÁ A NOTA
┌─────────────────┐       ┌───────────────────────────┐       ┌──────────────────────┐
│ ficha, notebook │       │ make conferir             │       │ contrato/rubrica.md  │
│ recomendação,   │ ────► │ completa? roda? os        │ ────► │ qualidade, defesa,   │
│ apresentação    │       │ números batem?            │       │ e uma pergunta ao    │
│ (na pasta       │       │ (não julga a qualidade)   │       │ vivo                 │
│  entrega/)      │       └───────────────────────────┘       └──────────────────────┘
└─────────────────┘
```

1. **A equipe escolhe a decisão** e preenche os entregáveis em `entrega/`.
2. **O `make conferir` verifica que a entrega está completa e roda.** Ele checa
   os arquivos e as seções exigidas, roda os notebooks **do zero** e confere que
   os números que a equipe declarou **batem** com o que o código recalcula. Ele
   **não julga a qualidade** — isso é da banca.
3. **A banca dá a nota pela rubrica**, olhando a qualidade do problema, do
   método, da recomendação e da apresentação, e faz **uma pergunta ao vivo**.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`** — todos os comandos começam com ele
* [ ] ~4 GB de RAM livres e ~4 GB de disco
* [ ] Um navegador (o JupyterLab abre nele)

> **Você não precisa instalar Python, Jupyter, pandas nem PostgreSQL.** Tudo
> roda dentro de containers.

### 🪟 Estou no Windows

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2, Docker
Desktop e `make`). No Windows, **todos os comandos são digitados no terminal do
Ubuntu (WSL)**, nunca no PowerShell. O JupyterLab você abre no navegador do
próprio Windows.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`:

| Sistema | Como instalar |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## 💿 Instalar

Você vai precisar do Docker aberto. Só isso.

1. `make instalar` — baixa as ferramentas prontas da Jornada (só na primeira
   vez; depois ficam guardadas no seu computador).
2. `make subir` — liga tudo e deixa o ambiente pronto com os dados da Liga.

Pronto. Comece pelo contrato em [contrato/README.md](./contrato/README.md).

Dica: se um dia aparecer "há versão nova", é porque a Jornada melhorou as
ferramentas. Enquanto você estiver no meio de um desafio, nada muda. Quando
quiser atualizar, feche os desafios abertos e rode `make atualizar`.

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_capstone.git
cd jornada_dados_ds_capstone
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ds_capstone ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ds_capstone` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

### 2. Confira o terreno

```bash
make verificar
```

Ele checa o Docker, as portas **9860** (PostgreSQL) e **9861** (JupyterLab) e a
memória. Se uma porta estiver ocupada, troque no arquivo `.env`.

### 3. Suba o ambiente

```bash
make subir
```

Na primeira vez ele **carrega os dados da Liga** do momento congelado e
constrói a tabela `analytics.pedidos` (44.846 pedidos, de 05/03 a 15/11/2026,
com semente fixa). No fim, mostra o endereço do JupyterLab.

### 4. Pegue o ponto de partida

```bash
make gabarito
```

O capstone **não tem gabarito de respostas** (a análise e a recomendação são da
equipe, e a nota é da banca). O que este comando faz é copiar os **modelos** do
contrato para a pasta `entrega/`, para a equipe preencher.

### 5. Abra o JupyterLab

No navegador: **http://localhost:9861**. Abre direto na pasta `entrega`.

### 6. Veja onde você está

```bash
make status
```

Mostra os serviços e, para cada entregável do contrato, se já está na pasta.

### 7. Confira a entrega

```bash
make conferir        # a entrega inteira
make conferir e=1    # só o entregável 1 (de 1 a 5, como na tabela do contrato)
```

Confere, item por item, se a entrega está completa e roda. No começo, tudo em
❌: a equipe ainda não entregou. Cada ❌ diz o que resolve.

---

## 📑 Os critérios de aceite (o que o `make conferir` exige)

O `make conferir` **não dá nota** — ele só verifica que a entrega está completa
e é **reprodutível**:

1. **Os arquivos existem e estão preenchidos**, com as seções que o contrato
   pede (a ficha tem Decisão, Indicador, Partes interessadas, Escopo, Hipóteses
   e Critérios de sucesso; a recomendação tem Recomendação, Impacto esperado,
   Limitações e Riscos; e assim por diante).
2. **Há pelo menos um notebook** em `entrega/notebooks/`.
3. **O `numeros.json` declara as chaves exigidas**: `decisao`, `indicador`,
   `baseline`, `metodo`, `impacto_estimado`, `n` e `semente`.
4. **Os notebooks rodam do zero**, sem erro, e gravam `artefatos/numeros.json`.
5. **Os números batem**: o que a equipe declarou no `numeros.json` é igual ao
   que o notebook recalcula. É o que prova que a recomendação reflete o código e
   que qualquer um reproduz o resultado.

Detalhe completo: [contrato/README.md](./contrato/README.md).

---

## ⚖️ A rubrica da banca (a nota)

A banca avalia a **qualidade**, que a conferência não julga: se o problema está
bem posto, se o método responde à decisão, se a recomendação é defensável e se a
apresentação convence. A rubrica completa, com os níveis e os pesos, está em
**[contrato/rubrica.md](./contrato/rubrica.md)**. Na banca há **uma pergunta ao
vivo**, que pode mudar uma premissa do caso.

---

## 🧭 Onde eu parei? Está completa?

```bash
make status      # os serviços e cada entregável do contrato na pasta
make conferir    # a entrega está completa e roda? item por item
```

Os dois só **leem** o ambiente e a pasta `entrega/`: pode rodar quantas vezes
quiser. Um ❌ no `conferir` sempre diz o que resolve.

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **JupyterLab** | http://localhost:9861 | onde a equipe trabalha |
| **PostgreSQL** | `localhost:9860`, banco `liga_sudoers`, usuário `sudoers`, senha `password` | os dados da Liga (`analytics.pedidos`) |

A tabela `analytics.pedidos` tem uma linha por pedido: data, UF, canal,
categoria, transportadora, forma de pagamento, cliente, valor, frete, peso,
prazo prometido, dias de entrega, atraso e devolução. De onde ela vem:
[carga/README.md](./carga/README.md).

---

## 📺 Recursos complementares

Vídeos do canal **[@TalkSudoers](https://www.youtube.com/@TalkSudoers)** que
ajudam em cada parte do contrato. São opcionais.

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos que ajudam no dia a dia.

**Do dado à decisão com IA**

- [Como usar dados para tomar decisões eficazes   Guia Completo de Análise de Dados](https://www.youtube.com/shorts/APn3exscQRI)
- [Dados na Tomada de Decisões  Como obter insights e direcionar sua empresa](https://www.youtube.com/shorts/eTZ0a0qvSmQ)
- [A IA É ESSENCIAL PARA TODAS AS EMPRESAS](https://www.youtube.com/shorts/8GQnKjAV8bM)
- [Relatórios ou Dashboards  A Verdade Sobre Dados!](https://www.youtube.com/shorts/Ps6pYTzwkXc)
- [Especificidade: os negativos que o modelo acerta](https://www.youtube.com/shorts/phW8kudmbnI)
- [A fórmula do Recall: VP ÷ (VP + FN)](https://www.youtube.com/shorts/R8uMKFJXIh8)
- [Falso Positivo x Falso Negativo: entenda a diferença](https://www.youtube.com/shorts/R64VmSkL-jg)
- [A fórmula da Precisão: VP ÷ (VP + FP)](https://www.youtube.com/shorts/lNCa-eJJVy0)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas e artigos mais longos, para quem quer ir além da trilha.

**Parte 1 — Problema e indicador**

- [Aula 07 - Metodologia CRISP-DM](https://www.youtube.com/watch?v=lYmb30gK3DU)
- [Aula 04 - Diferença entre Data Science e Machine Learning](https://www.youtube.com/watch?v=P5ma0mzMVgU)
- [Aula 01 - Por que Estatística é essencial na Ciência de Dados](https://www.youtube.com/watch?v=RhfRHeSh-7Q)

**Parte 2 — Preparação, análise e baseline**

- [Aula 06 - Analise de Dados](https://www.youtube.com/watch?v=xxafVAQxHro)
- [Aula 09 - Fazendo EDA no Tintanic (Classificação)](https://www.youtube.com/watch?v=YSgRP76UBq8)
- [Aula 06 - Correlação: Relação entre variáveis](https://www.youtube.com/watch?v=gAdAnDHBcaA)
- [Aula 07 - O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4)
- [Aula 04 - Amostragem e população](https://www.youtube.com/watch?v=j1DBGjyPVZ4)

**Parte 3 — Método e avaliação**

- [Aula 02 - Modelagem Supervisionada - Classificação](https://www.youtube.com/watch?v=iOxAR-nNzsw)
- [Aula 01 - Modelagem Supervisionada - Regressão](https://www.youtube.com/watch?v=eKaOJot51bM)
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw)
- [Aula 03 - Matrix de Confusão para Classificaçãoconfusao](https://www.youtube.com/watch?v=3Ssae0I67YA)
- [Aula 05 - Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88)
- [Aula 13 - Validação Cruzada](https://www.youtube.com/watch?v=_0CxkzVyFBM)
- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o)
- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)

**Parte 4 — Recomendação e impacto**

- [Data Modeling 10 - Fazendo Dashboards Analíticos](https://www.youtube.com/watch?v=pW93kToeiUE)
- [Aula 10-  Dashboard](https://www.youtube.com/watch?v=abdkaZMI46U)
- [Aula 05 - Tendências](https://www.youtube.com/watch?v=12IF4meoeu8)

**Parte 5 — Limitações, riscos e documentação**

- [Aula 11 - Interpretabilidade](https://www.youtube.com/watch?v=lQ6IwXyVeA4)
- [Aula 12 - Interpretabilidade Hands-on](https://www.youtube.com/watch?v=P6CL2bVlg98)
- [Aula 10 - Regularização (L1/L2)](https://www.youtube.com/watch?v=xO8PKn6Qidk)

**Parte 6 — Apresentação do estudo de caso**

- [Data Modeling 04 - Dashboards Operacionais](https://www.youtube.com/watch?v=ZLtfLNKB3l4)
- [Capítulo 06 — A Era da Análise: Quando os Dados se Tornaram Território](https://www.youtube.com/watch?v=IIWcsmJIFgw)

**Da análise à previsão**

- [Capítulo 06 — A Era da Análise: Quando os Dados se Tornaram Território](https://medium.com/@aquino.vale/cap%C3%ADtulo-06-a-era-da-an%C3%A1lise-quando-os-dados-se-tornaram-territ%C3%B3rio-30b7c5f8585e) — artigo
- [Capítulo 07 — A Era da Previsão: Quando os Dados Aprenderam a Antecipar](https://medium.com/@aquino.vale/cap%C3%ADtulo-07-a-era-da-previs%C3%A3o-quando-os-dados-aprenderam-a-antecipar-419e235acc4f) — artigo

**Transformar dado em informação**

- [Transformando dados em informação](https://medium.com/@aquino.vale/transformando-dados-em-informa%C3%A7%C3%A3o-393c8cb8298d) — artigo
<!-- videos:fim aprofundar -->

Deixe seu like e comentário nos vídeos do YouTube, isso ajuda e incentiva nosso trabalho.

---

## 📚 Material de apoio

* [📝 O contrato, em detalhe](./contrato/README.md) — entregáveis e critérios de aceite
* [⚖️ A rubrica da banca](./contrato/rubrica.md) — como a nota é dada
* [🪟 Preparando o Windows](./docs/windows.md) — WSL2, Docker Desktop e `make`
* [✅ Checklist da equipe](./docs/checklist.md) — para marcar o que já fez
* [❓ FAQ](./docs/faq.md) — erros comuns e como resolver
* [⌨️ Comandos](./docs/comandos.md) — todo `make` e o que ele faz
* [📖 Glossário](./docs/glossario.md) — baseline, indicador, impacto, causalidade...
* [🏗️ De onde vêm os dados](./carga/README.md) — o momento e a tabela `analytics.pedidos`

---

## 🧰 Comandos do dia a dia

```bash
make ajuda          # lista todos os comandos
make status         # onde eu parei? os serviços e cada entregável
make conferir       # a entrega está completa e roda? item por item
make gabarito       # copia os modelos do contrato para entrega/
make derruba        # para tudo, MANTENDO a sua entrega (use ao fim da aula)
make subir          # volta de onde parou
make diagnostico    # relatório completo para mandar à banca ou ao instrutor
make cenarios       # os chamados do dia a dia (treino, depois do contrato)
```

---

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece pelo contrato: [contrato/README.md](./contrato/README.md)
