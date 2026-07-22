# 🥟 Pipeline ETL — Loja de Pastel da Japonesa

Projeto desenvolvido a partir do desafio **Santander Dev Week 2023** (DIO),
adaptado para um caso de uso próprio: o atendimento de pedidos da **Loja de
Pastel da Japonesa**.

O objetivo é demonstrar, na prática, um pipeline **ETL (Extração,
Transformação e Carregamento)** que une dados, API e Inteligência Artificial
para automatizar o atendimento aos clientes, avisando com cordialidade o
status de preparo de cada pedido.

## 🔄 Como funciona o pipeline

```
data/pedidos.csv        API da loja               IA (GPT)              API da loja
   (IDs)         ─────►  detalhes do   ─────►   mensagem     ─────►   pedido atualizado
                         pedido                  personalizada
    EXTRAÇÃO                              TRANSFORMAÇÃO              CARREGAMENTO
```

1. **Extração**: os IDs dos pedidos são lidos de uma planilha (`data/pedidos.csv`)
   e, para cada ID, os dados completos do pedido (cliente, sabor, quantidade,
   status) são buscados na API da loja.
2. **Transformação**: cada pedido é transformado em uma mensagem cordial e
   personalizada usando o GPT-4 (via API da OpenAI), avisando o cliente sobre
   o andamento do seu pedido. Caso não haja uma chave da OpenAI configurada,
   uma mensagem de fallback (template local) é usada, para que o projeto
   funcione de ponta a ponta mesmo sem custo de API.
3. **Carregamento**: a mensagem gerada é enviada de volta para a API da loja,
   atualizando o pedido do cliente.

## 🗂️ Estrutura do projeto

```
pastel-da-japonesa-etl/
├── api/
│   └── mock_api.py       # API mock da loja (Flask), simula o sistema de pedidos
├── data/
│   └── pedidos.csv       # Planilha de origem com os IDs dos pedidos
├── src/
│   ├── api_client.py     # Cliente HTTP para falar com a API da loja
│   ├── extract.py        # Etapa de Extração
│   ├── transform.py      # Etapa de Transformação (IA)
│   ├── load.py           # Etapa de Carregamento
│   └── main.py           # Orquestra o pipeline completo
├── requirements.txt
├── .env.example
└── README.md
```

## ▶️ Como rodar o projeto

### 1. Clone o repositório e instale as dependências

```bash
git clone https://github.com/seu-usuario/pastel-da-japonesa-etl.git
cd pastel-da-japonesa-etl
python -m venv venv
source venv/bin/activate   # no Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Se você tiver uma chave da OpenAI, adicione em `OPENAI_API_KEY` no `.env`.
Não é obrigatório — sem a chave, o pipeline usa mensagens de fallback.

### 3. Suba a API mock da loja (em um terminal)

```bash
python api/mock_api.py
```

A API vai rodar em `http://localhost:5000`.

### 4. Rode o pipeline ETL (em outro terminal, a partir da raiz do projeto)

```bash
python src/main.py
```

Você verá no console as 3 etapas rodando: extração dos pedidos, geração das
mensagens personalizadas e o envio de volta para a API da loja.

## 💡 Exemplo de saída

```
Etapa 2/3: Transformação (gerando mensagens com IA)...
  - Kenji Tanaka: Olá, Kenji! 🥟 Seu pastel de camarão já está sendo preparado com carinho...
  - Rafael Lima: Rafael, seu pedido de 3 pastéis de frango com catupiry está pronto para retirada! 😄
```

## 🛠️ Tecnologias utilizadas

- Python 3.11+
- Flask (API mock)
- Requests
- OpenAI API (GPT-4o-mini)
- python-dotenv

## 📌 Sobre o projeto

Este projeto foi criado como exercício prático do curso **Santander Dev Week
2023** da [DIO (Digital Innovation One)](https://www.dio.me), replicando o
conceito do pipeline ETL original em um contexto próprio, para compor
portfólio.

---
Feito com 🥟 e ☕ para a Loja de Pastel da Japonesa.
