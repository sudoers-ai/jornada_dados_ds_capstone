# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. A equipe usa só os comandos do README.

O capstone fecha com um **contrato** (a recomendação à banca). Os **chamados**
são o treino do dia a dia: pedidos reais do produto de dados da Liga, cada um
com um defeito de análise que a equipe conserta.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo da equipe, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container do Jupyter), o mesmo desenho
dos outros repositórios da Jornada. Um pré-requisito que falta vira
`Recusa("o que fazer")`. O estado fica em `.cenarios.json` e `chamados/`, os
dois fora do git. As tabelas dos chamados ficam no schema `chamados` do banco.

Como no resto da Jornada de DS, a conferência confere os **números** (os
cálculos, os totais, as taxas). A **narrativa** e a **recomendação** que a
equipe leva à banca não são julgadas aqui — vão para o Cogno, que pede ao
professor a validação manual. Por isso cada chamado se resolve produzindo o
número honesto, a partir de `analytics.pedidos`.

## As regras

* **Nenhum atalho resolve.** O `make gabarito` (os modelos do contrato) e o `make carregar` não fecham chamado.
* **Só vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu.
* **A conferência refaz a conta** a partir de `analytics.pedidos`, e o `dados_intactos()` recusa se
  alguém mexeu nos pedidos (o chamado se resolve na análise, não nos dados).
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O chamado |
|---|---|
| `j1` | "O ticket médio do app está absurdo" |
| `j2` | "A soma por categoria não bate" |
| `j3` | "A taxa de atraso parece baixa demais" |

## Os três do Pleno

| | O chamado |
|---|---|
| `p1` | "A Barato Fretes devolve mais — a culpa é dela?" |
| `p2` | "Economizamos tirando a Barato Fretes?" |
| `p3` | "A receita despencou no último mês?" |

## Os três do Sênior

| | O chamado |
|---|---|
| `s1` | "A diretoria não vê a margem" |
| `s2` | "Os números mudam de um slide para o outro" |
| `s3` | "O cupom médio não diz para onde o orçamento vai" |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

Com `s=`, o teste também roda cada `PASTA/<c>.errada*.py` e confere que a
conferência **recusa**. O teste guarda e devolve o estado da equipe, e falha se
algo fora do schema `chamados` mudar.
