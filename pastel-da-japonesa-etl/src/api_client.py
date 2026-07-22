"""
Cliente HTTP para conversar com a API da Loja de Pastel da Japonesa.
"""

import os
import requests

API_URL = os.getenv("API_URL", "http://localhost:5000")


def buscar_pedido(id_pedido: str) -> dict:
    """Busca os detalhes de um pedido pelo ID (etapa de Extração)."""
    resposta = requests.get(f"{API_URL}/pedidos/{id_pedido}")
    resposta.raise_for_status()
    return resposta.json()


def atualizar_pedido(id_pedido: str, dados: dict) -> dict:
    """Atualiza um pedido, por exemplo enviando a mensagem gerada pela IA (etapa de Carregamento)."""
    resposta = requests.put(f"{API_URL}/pedidos/{id_pedido}", json=dados)
    resposta.raise_for_status()
    return resposta.json()
