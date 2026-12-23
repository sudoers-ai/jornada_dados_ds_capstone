# 📝 O contrato

> ⬅️ [README principal](../README.md) · A rubrica da banca: [rubrica.md](./rubrica.md)

A Liga Sudoers contrata a sua equipe (sênior) para apoiar **uma decisão de
negócio** com dados. Não é hora avulsa: é um contrato fechado, com entregáveis
e critérios de aceite. A nota é da banca; os critérios de aceite são do
`make conferir`.

## A decisão é da equipe

Escolham **uma** decisão real da Liga que os dados de `analytics.pedidos`
permitam apoiar. Alguns exemplos (não é preciso usar nenhum):

- A Liga deve **parar de usar uma transportadora** nas entregas, apesar do preço?
- Vale mudar a **regra de frete** (grátis acima de um valor)?
- A **campanha de cupom** aumenta a receita por cliente ou só antecipa compras?
- Em quais **UFs ou categorias** o atraso mais machuca a recompra?

A decisão precisa de um **indicador** mensurável a partir dos dados e de um
**baseline** (o número de hoje, sem a mudança).

## Os entregáveis (na pasta `entrega/`)

| # | Arquivo | O que precisa ter |
|---|---|---|
| 1 | `ficha_problema.md` | as seções **Decisão**, **Indicador**, **Partes interessadas**, **Escopo**, **Hipóteses** e **Critérios de sucesso** |
| 2 | `notebooks/*.ipynb` | o(s) notebook(s) que leem `analytics.pedidos`, calculam o baseline, aplicam o método e **gravam `artefatos/numeros.json`** |
| 2 | `numeros.json` | os números que a equipe **afirma** na recomendação (ver abaixo) |
| 3 | `model_card.md` | as seções **Método**, **Dados** e **Limitações** |
| 4 | `recomendacao.md` | as seções **Recomendação**, **Impacto esperado**, **Limitações** e **Riscos**; usa os números do `numeros.json` do entregável 2, já preenchido |
| 5 | `apresentacao.md` | as seções **Decisão**, **Evidência** e **Recomendação** (a narrativa da banca) |

Os modelos de cada arquivo estão em [modelo_entrega/](./modelo_entrega/). O
comando `make gabarito` copia todos para `entrega/`.

## O `numeros.json`

É a ponte entre o que a equipe **escreve** e o que o código **calcula**. A
equipe declara nele:

| Chave | O que é |
|---|---|
| `decisao` | a decisão, em uma frase (texto) |
| `indicador` | o indicador e como é calculado (texto) |
| `baseline` | o valor do indicador hoje, sem a mudança (número) |
| `metodo` | o valor do indicador segundo o método/cenário proposto (número) |
| `impacto_estimado` | o ganho estimado (número; normalmente `baseline` − `metodo` ou o contrário) |
| `n` | o tamanho da amostra usada (número) |
| `semente` | a semente fixa dos dados (número; é **42**) |

O notebook, ao rodar, **recalcula** essas chaves numéricas e grava em
`artefatos/numeros.json`. O `make conferir` compara os dois: se não baterem, a
recomendação está afirmando um número que o código não reproduz.

## Os critérios de aceite (o `make conferir`)

Para conferir só um entregável da tabela, use o número dele: `make conferir e=1`.

A entrega é **aceita** (não é nota) quando:

1. todos os arquivos acima existem, estão preenchidos e têm as seções exigidas
   (o modelo copiado sem texto da equipe não conta, nem o `PREENCHA` do
   `numeros.json`);
2. há ao menos um notebook em `entrega/notebooks/`;
3. o `numeros.json` traz todas as chaves, e as numéricas são números;
4. os notebooks rodam **do zero**, sem erro, e gravam `artefatos/numeros.json`;
5. os números declarados **batem** com os recalculados (reprodutível).

O `make conferir` **não julga a qualidade**: uma entrega pode ser aceita e,
ainda assim, receber nota baixa da banca se a decisão for mal posta ou a
recomendação, frágil.

## O que a equipe entrega para fechar o contrato

- O repositório com a pasta `entrega/` preenchida e `make conferir` verde.
- A apresentação à banca (a partir de `apresentacao.md`), com a defesa ao vivo.
