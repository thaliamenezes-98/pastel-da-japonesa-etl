"""
Etapa de EXTRAÇÃO.

1. Lê a planilha (data/pedidos.csv) e extrai os IDs dos pedidos.
2. Para cada ID, consulta a API da loja para obter os dados completos do pedido.
"""

import csv

from api_client import buscar_pedido


def extrair_ids(caminho_csv: str = "data/pedidos.csv") -> list[str]:
    ids = []
    with open(caminho_csv, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            ids.append(linha["id"])
    return ids


def extrair_pedidos(caminho_csv: str = "data/pedidos.csv") -> list[dict]:
    ids = extrair_ids(caminho_csv)
    pedidos = []
    for id_pedido in ids:
        try:
            pedido = buscar_pedido(id_pedido)
            pedidos.append(pedido)
        except Exception as erro:
            print(f"[Extração] Falha ao buscar pedido {id_pedido}: {erro}")
    return pedidos
