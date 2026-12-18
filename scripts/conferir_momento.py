# -*- coding: utf-8 -*-
"""
Confere que o banco carregado bate, byte a byte, com o MOMENTO congelado.

Para cada tabela do momento (public OLTP + o universo inteiro no schema liga),
exporta as linhas ordenadas pela chave no formato CSV do Postgres, calcula o
sha256 e compara com o sha256 gravado em liga.momento (do MOMENTO.json). Verde
= os dados do momento estao intactos; vermelho (saida != 0) = alguem mexeu.

NAO olha o schema analytics (a base do curso, construida pela extensao): so o
momento. Roda dentro do jupyter (o gancho LIGA_CMD_CONFERIR do liga.mk chama).
"""
import hashlib
import os
import subprocess
import sys

PG = dict(host=os.getenv("PGHOST", "postgres"), user=os.getenv("PGUSER", "sudoers"),
          db=os.getenv("PGDATABASE", "liga_sudoers"))
os.environ.setdefault("PGPASSWORD", "password")

# (arquivo no MOMENTO.json, SELECT que reproduz as linhas congeladas)
TABELAS = [
    ("categorias.csv", "SELECT id, descricao FROM public.categorias ORDER BY id"),
    ("produtos.csv", "SELECT id, id_categoria, descricao, valor_unit FROM public.produtos ORDER BY id"),
    ("pessoas.csv", "SELECT id, nome, sexo, dt_nasc FROM public.pessoas ORDER BY id"),
    ("pedidos.csv", "SELECT id, id_pessoa, dt_venda, valor_total FROM public.pedidos ORDER BY id"),
    ("itens_pedidos.csv", "SELECT id_pedido, id_produto, qtde, valor_total FROM public.itens_pedidos ORDER BY id_pedido, id_produto"),
    ("auditoria_pedidos.csv", "SELECT id_pedido, dispositivo, geohash, telefone FROM public.auditoria_pedidos ORDER BY id_pedido"),
    ("universo/categorias.csv", "SELECT id, descricao, atributos_esperados FROM liga.categorias ORDER BY id"),
    ("universo/produtos.csv", "SELECT id, id_categoria, categoria, descricao, valor_unit, atributos, estoque, ativo FROM liga.produtos ORDER BY id"),
    ("universo/pessoas.csv", "SELECT id, nome, sexo, dt_nasc, cpf, email, telefone, uf, cidade, dispositivo_padrao, device_id, created_at FROM liga.pessoas ORDER BY id"),
    ("universo/dispositivos.csv", "SELECT device_id, modelo, so, qtd_donos, compartilhado FROM liga.dispositivos ORDER BY device_id"),
    ("universo/pedidos.csv", "SELECT id, id_pessoa, dt_venda, valor_total, fraude, motivo_fraude, geohash, lat, lon, dispositivo, device_id, uf, telefone FROM liga.pedidos ORDER BY id"),
    ("universo/itens_pedidos.csv", "SELECT id_pedido, id_produto, descricao, categoria, qtde, valor_unit, valor_total FROM liga.itens_pedidos ORDER BY id_pedido, id_produto"),
    ("universo/eventos.csv", "SELECT id, id_pessoa, ts, dia, id_sessao, tipo_evento, id_produto, categoria, dispositivo, device_id, geohash, duracao_ms FROM liga.eventos ORDER BY id"),
    ("universo/reviews.csv", "SELECT id, id_produto, id_pessoa, id_pedido, nota, titulo, comentario, compra_verificada, created_at FROM liga.reviews ORDER BY id"),
    ("universo/aneis_fraude.csv", "SELECT id_anel, dispositivo, device_id, telefone FROM liga.aneis_fraude ORDER BY id_anel"),
    ("universo/aneis_fraude_membros.csv", "SELECT id_anel, id_pessoa FROM liga.aneis_fraude_membros ORDER BY id_anel, id_pessoa"),
]


def psql(sql, copy=False):
    if copy:
        sql = "\\copy (%s) TO STDOUT WITH (FORMAT csv)" % sql
    cmd = ["psql", "-h", PG["host"], "-U", PG["user"], "-d", PG["db"], "-tAqX", "-c", sql]
    return subprocess.run(cmd, capture_output=True, check=True).stdout


def main():
    if subprocess.run(["psql", "-h", PG["host"], "-U", PG["user"], "-d", PG["db"],
                       "-tAqX", "-c", "SELECT to_regclass('liga.momento')"],
                      capture_output=True, text=True).stdout.strip() in ("", None):
        print("  X nao achei liga.momento (o banco esta carregado?)")
        return 1
    falhou = 0
    for arq, sel in TABELAS:
        esp = psql("SELECT conteudo->'arquivos'->'%s'->>'sha256' FROM liga.momento LIMIT 1" % arq).decode().strip()
        got = hashlib.sha256(psql(sel, copy=True)).hexdigest()
        if esp == got:
            print("  ok    %s" % arq)
        else:
            print("  ERRO  %s  banco=%s  momento=%s" % (arq, got, esp))
            falhou = 1
    if falhou:
        print("  MOMENTO DIVERGENTE: restaure com make restaurar-momento.")
    else:
        print("  MOMENTO CONFERIDO: todas as tabelas batem byte a byte.")
    return falhou


if __name__ == "__main__":
    sys.exit(main())
