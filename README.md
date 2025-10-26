API Flask de Gerenciamento de Carros
Este é um projeto de estudo para criar uma API RESTful de CRUD (Create, Read, Update, Delete) para gerenciamento de carros.

O projeto é construído em Python usando o framework Flask, Flask-SQLAlchemy para ORM, e se conecta a um banco de dados MySQL. Também inclui um front-end simples em HTML para interagir com os dados.

1. Pré-requisitos
Antes de começar, você precisará ter instalado em sua máquina:

Python 3.8 ou superior

Um servidor MySQL (recomenda-se o uso do XAMPP, que inclui MySQL e phpMyAdmin)

Postman (para testar os endpoints da API)

2. Configuração do Ambiente
Siga estes passos para configurar o projeto em uma nova máquina.

a. Instalar Dependências
Navegue até a pasta raiz do projeto (API_FLASK).

Crie um ambiente virtual:

Bash
python -m venv .venv

Ative o ambiente virtual:

Windows: .venv\Scripts\activate
-
macOS/Linux: source .venv/bin/activate

Instale as bibliotecas necessárias:

Bash

pip install -r requirements.txt
-

b. Configurar o Banco de Dados (MySQL)
Inicie seu servidor MySQL (ex: inicie os módulos Apache e MySQL no painel do XAMPP).

Abra seu gerenciador de banco de dados (ex: http://localhost/phpmyadmin).

Execute o script CreateDatabase.sql (incluso no projeto) para criar o banco Pycodebr e a tabela carros com dados iniciais.

c. Criar Variáveis de Ambiente
Na pasta raiz do projeto (API_FLASK), crie um arquivo chamado .env.

Copie e cole o conteúdo abaixo neste arquivo. (Este arquivo informa ao Python como se conectar ao seu banco).

# .env
DATABASE_URL="mysql+pymysql://root:@localhost/Pycodebr"
(Esta é a configuração padrão do XAMPP: usuário root e senha vazia )

3. Executando a Aplicação
Com o ambiente ativado (.venv) e o banco de dados rodando, inicie o servidor Flask:

Bash

python run.py

A aplicação estará disponível nos seguintes endereços:

Front-end: http://127.0.0.1:5000/
API (Base): http://127.0.0.1:5000/api

4. Testando os Endpoints da API (Postman)
Use o Postman para testar os endpoints da API.

1. Listar todos os Carros (GET)
URL: GET http://127.0.0.1:5000/api/carros

Body: none

Resposta (200 OK): JSON com a lista de todos os carros.

2. Criar um novo Carro (POST)
URL: POST http://127.0.0.1:5000/api/carros

Body: raw (JSON)

Exemplo de Body:

JSON

{
    "marca": "NovaMarca",
    "modelo": "NovoModelo",
    "ano": 2025
}
Resposta (201 Created): JSON com os dados do carro recém-criado.

3. Atualizar um Carro (PUT)
URL: PUT http://127.0.0.1:5000/api/carros/<id>

Substitua <id> pelo ID do carro, ex: /api/carros/1

Body: raw (JSON)

Exemplo de Body:

JSON

{
    "modelo": "Modelo Atualizado",
    "ano": 2026
}
Resposta (200 OK): JSON com os dados do carro atualizado.

4. Deletar um Carro (DELETE)
URL: DELETE http://127.0.0.1:5000/api/carros/<id>

Substitua <id> pelo ID do carro, ex: /api/carros/1

Body: none

Resposta (200 OK): JSON com mensagem de sucesso.