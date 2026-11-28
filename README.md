# FinPlan – Gerenciador Financeiro

API REST desenvolvida em Django REST Framework para gerenciamento financeiro pessoal, permitindo organizar contas, categorias, lançamentos financeiros e metas.

## Tecnologias utilizadas

- Python
- Django
- Django REST Framework
- PostgreSQL
- Simple JWT
- Django Filter
- drf-spectacular (Swagger/OpenAPI)

## Funcionalidades

- Cadastro, consulta, atualização e exclusão de contas.
- Gerenciamento de categorias de receitas e despesas.
- Registro e gerenciamento de lançamentos financeiros.
- Cadastro e acompanhamento de metas financeiras.
- Autenticação e autorização utilizando JWT.
- Separação dos dados por usuário.
- Exclusão lógica de registros.
- Paginação dos resultados.
- Pesquisa, ordenação e filtros por parâmetros da URL.
- Cache nas listagens da API.
- Documentação interativa com Swagger.

## Estrutura do projeto

```text
finplan/
├── config/
├── core/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── .env
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/igoroliveira77/FinPlan.git
cd FinPlan
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

No Windows CMD:

```cmd
.venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar o ambiente (.env)

Crie um arquivo chamado `.env` na raiz do projeto, utilizando a seguinte estrutura:

```env
SECRET_KEY=sua_chave_secreta
DEBUG=True

DB_NAME=finplan
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=5432
```

Substitua os valores pelas configurações do seu ambiente PostgreSQL.

**Importante:** não compartilhe o arquivo `.env` nem envie suas credenciais para o GitHub.

### 6. Configurar o banco de dados

Crie um banco de dados PostgreSQL chamado `finplan`.

### 7. Executar as migrações

```bash
python manage.py migrate
```

### 8. Iniciar o servidor

```bash
python manage.py runserver
```

O servidor estará disponível em:

`http://127.0.0.1:8000/`

## Documentação da API

A documentação interativa está disponível através do Swagger:

`http://127.0.0.1:8000/api/docs/`

O schema OpenAPI pode ser acessado em:

`http://127.0.0.1:8000/api/schema/`

## Endpoints

A API utiliza versionamento através do prefixo `/api/v1/`.

| Recurso | Endpoint |
|---|---|
| Contas | `/api/v1/contas/` |
| Categorias | `/api/v1/categorias/` |
| Lançamentos | `/api/v1/lancamentos/` |
| Metas financeiras | `/api/v1/metas/` |

As operações utilizam os métodos HTTP GET, POST, PUT, PATCH e DELETE, respeitando as permissões de autenticação.

## Autenticação JWT

A API utiliza JSON Web Token (JWT) para autenticação.

**Obter tokens:**

`POST /api/token/`

**Atualizar token:**

`POST /api/token/refresh/`

As requisições aos endpoints protegidos devem enviar o token de acesso no cabeçalho:

```http
Authorization: Bearer SEU_TOKEN
```

## Banco de dados

O projeto utiliza PostgreSQL para armazenamento dos dados financeiros.

## Autores

Desenvolvido por **José Igor e Antônio Marcos**.

GitHub: https://github.com/igoroliveira77