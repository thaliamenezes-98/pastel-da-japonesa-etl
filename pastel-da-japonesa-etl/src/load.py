"""
Etapa de CARREGAMENTO.

Envia a mensagem gerada na Transformação de volta para a API da loja,
atualizando o pedido do cliente.
"""

from api_client import atualizar_pedido


def carregar_pedidos(pedidos: list[dict]) -> None:
    for pedido in pedidos:
        atualizar_pedido(pedido["id"], {"mensagem": pedido["mensagem"]})
        print(f"[Carregamento] Pedido {pedido['id']} atualizado com sucesso.")
