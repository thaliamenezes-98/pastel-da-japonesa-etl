"""
Pipeline ETL - Loja de Pastel da Japonesa

Extração  -> lê a planilha de pedidos e busca detalhes na API da loja
Transformação -> usa IA para gerar mensagens cordiais para cada cliente
Carregamento -> envia as mensagens de volta para a API da loja

Antes de rodar, inicie a API mock em outro terminal:
    python api/mock_api.py
"""

from dotenv import load_dotenv

load_dotenv()

from extract import extrair_pedidos
from transform import transformar_pedidos
from load import carregar_pedidos


def main():
    print("Iniciando pipeline ETL da Loja de Pastel da Japonesa...\n")

    print("Etapa 1/3: Extração dos pedidos...")
    pedidos = extrair_pedidos()
    print(f"  {len(pedidos)} pedido(s) extraído(s).\n")

    print("Etapa 2/3: Transformação (gerando mensagens com IA)...")
    pedidos = transformar_pedidos(pedidos)
    for pedido in pedidos:
        print(f"  - {pedido['cliente']}: {pedido['mensagem']}")
    print()

    print("Etapa 3/3: Carregamento (enviando mensagens de volta para a API)...")
    carregar_pedidos(pedidos)

    print("\nPipeline concluído com sucesso!")


if __name__ == "__main__":
    main()
