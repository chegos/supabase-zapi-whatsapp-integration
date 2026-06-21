# 📲 Integração Supabase + Z-API com Python

Projeto desenvolvido como desafio técnico para vaga de estágio.

O sistema busca contatos armazenados no Supabase e envia mensagens personalizadas via Z-API (WhatsApp).

## 🚀 Funcionalidades

* Conexão com banco de dados Supabase
* Leitura de contatos cadastrados
* Limite de até 3 contatos por execução
* Personalização da mensagem com o nome do contato
* Envio de mensagens via Z-API
* Uso de variáveis de ambiente (.env)
* Estrutura organizada em serviços

## 🛠 Tecnologias Utilizadas

* Python 3
* Supabase
* Z-API
* Requests
* Python Dotenv

## 📁 Estrutura do Projeto

```text
Projeto-Zapi/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
│
└── services/
    ├── supabase_service.py
    └── zapi_service.py
```

## 🗄 Configuração da Tabela no Supabase

Criar uma tabela chamada:

```sql
contatos
```

Campos:

| Campo    | Tipo |
| -------- | ---- |
| id       | int8 |
| nome     | text |
| telefone | text |

Exemplo de registros:

| id | nome  | telefone      |
| -- | ----- | ------------- |
| 1  | João  | 5511999999999 |
| 2  | Maria | 5511888888888 |
| 3  | Pedro | 5511777777777 |

## ⚙️ Variáveis de Ambiente

Criar um arquivo `.env` na raiz do projeto:

```env
SUPABASE_URL=sua_url_do_supabase
SUPABASE_KEY=sua_chave_do_supabase

ZAPI_INSTANCE_ID=sua_instancia
ZAPI_TOKEN=seu_token
ZAPI_CLIENT_TOKEN=seu_client_token
```

## 📦 Instalação

Clone o repositório:

```bash
git clone <url-do-repositorio>
```

Acesse a pasta:

```bash
cd Projeto-Zapi
```

Crie e ative um ambiente virtual:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## ▶️ Executando o Projeto

```bash
python main.py
```

## 📋 Exemplo de Saída

```text
Mensagem enviada para João - Status 200
Mensagem enviada para Maria - Status 200
Mensagem enviada para Pedro - Status 200
```

## 📌 Observações

* O projeto utiliza o plano gratuito do Supabase.
* O projeto utiliza o plano gratuito da Z-API.
* O arquivo `.env` não deve ser enviado ao GitHub.
* A tabela deve possuir permissão de leitura para a chave utilizada na aplicação.

## 👨‍💻 Autor

Luis Fernando Rodrigues
