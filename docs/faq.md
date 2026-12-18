# ❓ FAQ

> ⬅️ [README principal](../README.md)

### `make subir` falhou dizendo que a porta está ocupada

Outro programa usa a 9860 ou a 9861. Abra o `.env` e troque a porta (ex.:
`PORTA_JUPYTER=9871`), salve e rode `make subir` de novo. O endereço muda junto.

### `make conferir` diz que falta um arquivo, mas eu criei

Confira se o arquivo está **dentro de `entrega/`** e com o nome exato
(`ficha_problema.md`, `recomendacao.md`, `model_card.md`, `apresentacao.md`,
`numeros.json`). O `make status` lista o que ele está vendo.

### `make conferir` diz que uma seção falta

Cada arquivo precisa de títulos `##` com os nomes que o contrato pede (veja
[contrato/README.md](../contrato/README.md)). A conferência procura o título,
sem ligar para acento ou caixa.

### `make conferir` diz que o notebook quebrou

O `make conferir` roda o notebook **do zero**, como a banca faria. Abra o
notebook no JupyterLab, use **Kernel → Restart and Run All** e corrija a célula
que falhar. O notebook não pode depender de nada rodado à mão antes.

### `make conferir` diz que os números não batem

O que a equipe escreveu em `numeros.json` é diferente do que o notebook grava
em `artefatos/numeros.json`. Rode o notebook do zero, veja o número que ele
calcula e copie esse número para o `numeros.json`. Eles têm de ser os mesmos.

### Onde o capstone tem gabarito?

Não tem gabarito de respostas: a decisão e a recomendação são da equipe, e a
nota é da banca. O `make gabarito` só traz os **modelos** para preencher.

### Perdi o meu trabalho depois do `make limpar`?

`make limpar` apaga só o **banco**. A pasta `entrega/` continua no disco. Para
só encerrar sem apagar nada, use `make derruba`.

### Posso usar um modelo de IA?

Pode, se ele ajudar a decisão (resumir texto, classificar). Documente no
`model_card.md` e nos riscos. A conferência não exige IA.

Não resolveu? Rode `make diagnostico` e mande a saída ao instrutor.
