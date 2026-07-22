"""
API mock da Loja de Pastel da Japonesa.

Simula o sistema interno da loja, onde os pedidos ficam armazenados.
Faz o papel da "API da Santander Dev Week 2023" no desafio original,
mas aqui representando o sistema de pedidos da lanchonete.

Endpoints:
    GET  /pedidos            -> lista todos os pedidos
    GET  /pedidos/<id>       -> retorna os detalhes de um pedido
    PUT  /pedidos/<id>       -> atualiza um pedido (ex: adiciona a mensagem gerada pela IA)
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# "Banco de dados" em memória com os pedidos da loja
pedidos = {
    "1": {
        "id": "1",
        "cliente": "Marina Souza",
        "sabor": "Carne com queijo",
        "quantidade": 2,
        "status": "recebido",
        "mensagem": None,
    },
    "2": {
        "id": "2",
        "cliente": "Kenji Tanaka",
        "sabor": "Camarão",
        "quantidade": 1,
        "status": "em preparo",
        "mensagem": None,
    },
    "3": {
        "id": "3",
        "cliente": "Rafael Lima",
        "sabor": "Frango com catupiry",
        "quantidade": 3,
        "status": "pronto para retirada",
        "mensagem": None,
    },
    "4": {
        "id": "4",
        "cliente": "Ana Beatriz",
        "sabor": "Pizza (calabresa)",
        "quantidade": 2,
        "status": "recebido",
        "mensagem": None,
    },
    "5": {
        "id": "5",
        "cliente": "Yuki Ishikawa",
        "sabor": "Doce de banana com canela",
        "quantidade": 4,
        "status": "em preparo",
        "mensagem": None,
    },
}


@app.get("/pedidos")
def listar_pedidos():
    return jsonify(list(pedidos.values()))


@app.get("/pedidos/<id_pedido>")
def obter_pedido(id_pedido):
    pedido = pedidos.get(id_pedido)
    if pedido is None:
        return jsonify({"erro": "Pedido não encontrado"}), 404
    return jsonify(pedido)


@app.put("/pedidos/<id_pedido>")
def atualizar_pedido(id_pedido):
    pedido = pedidos.get(id_pedido)
    if pedido is None:
        return jsonify({"erro": "Pedido não encontrado"}), 404

    dados = request.get_json(force=True)
    pedido.update(dados)
    pedidos[id_pedido] = pedido
    return jsonify(pedido)


if __name__ == "__main__":
    app.run(port=5000, debug=True)
