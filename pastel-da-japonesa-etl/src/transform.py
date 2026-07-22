"""
Etapa de TRANSFORMAÇÃO.

Usa a API da OpenAI (GPT) para transformar os dados de cada pedido em uma
mensagem cordial e personalizada para o cliente, avisando sobre o status
do seu pedido de pastel.

Caso a variável de ambiente OPENAI_API_KEY não esteja configurada, o
projeto ainda funciona: uma mensagem gerada por template local é usada
no lugar, para que o pipeline rode de ponta a ponta mesmo sem a chave.
"""

import os

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MODELO = "gpt-4o-mini"  # pode trocar por outro modelo disponível na sua conta OpenAI


def _prompt(pedido: dict) -> str:
    return (
        "Você é a atendente da 'Loja de Pastel da Japonesa'. "
        "Escreva uma mensagem curta, calorosa e cordial para o cliente abaixo, "
        "informando o status do pedido dele. Use no máximo 2 frases, "
        "seja simpático(a) e use emojis com moderação.\n\n"
        f"Cliente: {pedido['cliente']}\n"
        f"Sabor do pastel: {pedido['sabor']}\n"
        f"Quantidade: {pedido['quantidade']}\n"
        f"Status atual: {pedido['status']}\n"
    )


def _mensagem_local(pedido: dict) -> str:
    """Mensagem de fallback, usada quando não há OPENAI_API_KEY configurada."""
    status_frases = {
        "recebido": "recebemos seu pedido e já vamos começar o preparo",
        "em preparo": "seu pastel já está sendo preparado com muito carinho",
        "pronto para retirada": "seu pedido está pronto e te esperando",
    }
    frase_status = status_frases.get(
        pedido["status"], f"seu pedido está com status '{pedido['status']}'"
    )
    return (
        f"Olá, {pedido['cliente']}! 🥟 {frase_status.capitalize()} "
        f"({pedido['quantidade']}x {pedido['sabor']}). Obrigado por escolher a "
        "Loja de Pastel da Japonesa!"
    )


def _mensagem_openai(pedido: dict) -> str:
    from openai import OpenAI

    cliente_openai = OpenAI(api_key=OPENAI_API_KEY)
    resposta = cliente_openai.chat.completions.create(
        model=MODELO,
        messages=[{"role": "user", "content": _prompt(pedido)}],
    )
    return resposta.choices[0].message.content.strip()


def gerar_mensagem(pedido: dict) -> str:
    if OPENAI_API_KEY:
        try:
            return _mensagem_openai(pedido)
        except Exception as erro:
            print(f"[Transformação] Falha ao chamar OpenAI, usando fallback local: {erro}")
    return _mensagem_local(pedido)


def transformar_pedidos(pedidos: list[dict]) -> list[dict]:
    for pedido in pedidos:
        pedido["mensagem"] = gerar_mensagem(pedido)
    return pedidos
