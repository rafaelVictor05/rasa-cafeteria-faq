# Chatbot Cafeteria - Café da Esquina

Chatbot para atendimento automatizado do **Café da Esquina**, construído com [Rasa Open Source](https://rasa.com/). O bot responde perguntas frequentes dos clientes via chat, como horário de funcionamento, cardápio e localização.

## Desenvolvido por

- Frederico Pessoa Barbosa
- Guilherme Dilio de Souza
- Jorge Luiz Patrocinio dos Santos
- Rafael Victor Redoval De Souza

## Funcionalidades

| Intenção                 | Exemplos de mensagem                                |
| ------------------------ | --------------------------------------------------- |
| Saudação                 | "oi", "bom dia", "e aí"                             |
| Despedida                | "tchau", "até logo", "valeu"                        |
| Horário de funcionamento | "que horas vocês abrem?", "horário"                 |
| Cardápio                 | "o que tem para comer?", "quais as opções de café?" |
| Localização              | "onde vocês ficam?", "qual o endereço?"             |

## Pré-requisitos

- Python 3.8+
- pip

## Instalação

```bash
# Criar e ativar ambiente virtual
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # Linux/Mac

# Instalar dependências
pip install rasa
```

## Como usar

### 1. Treinar o modelo

```bash
rasa train
```

### 2. Conversar com o bot

```bash
# Certifique-se de que o venv está ativado
rasa run --enable-api --cors "*"
```

Em outro terminal, rode o frontend:

```bash
python -m http.server 8000
```

Em outro terminal, rode o actions:

```bash
rasa run actions
```

O servidor sobe em `http://localhost:5005`. Para enviar uma mensagem via REST:

```bash
curl -X POST http://localhost:5005/webhooks/rest/webhook \
  -H "Content-Type: application/json" \
  -d '{"sender": "usuario", "message": "oi"}'
```

## Estrutura do projeto

```
chatbot_cafeteria/
├── data/
│   ├── nlu.yml        # Exemplos de treinamento por intenção
│   ├── stories.yml    # Fluxos de conversa
│   └── rules.yml      # Regras de comportamento
├── actions/
│   └── actions.py     # Ações customizadas (Python)
├── models/            # Modelos treinados (gerado pelo rasa train)
├── config.yml         # Pipeline NLU e políticas de diálogo
├── domain.yml         # Intenções, respostas e configuração de sessão
├── credentials.yml    # Credenciais de canais (REST, Slack, etc.)
└── endpoints.yml      # Endpoints do action server
```

## Canais suportados

O bot está configurado para o canal **REST**. Para integrar com outros canais (Facebook Messenger, Slack, Mattermost), edite `credentials.yml` com as credenciais correspondentes.
