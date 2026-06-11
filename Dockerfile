# Usar a imagem base Python
FROM python:3.10-slim

# Instalar dependências do sistema necessárias
RUN apt-get update && apt-get install -y curl build-essential libpq-dev

# Instalar Poetry
RUN curl -sSL https://install.python-poetry.org | python3 -

# Adicionar Poetry ao PATH
ENV PATH="/root/.local/bin:$PATH"

# Copiar os arquivos do projeto
WORKDIR /app
COPY pyproject.toml poetry.lock /app/

# Instalar as dependências usando Poetry
RUN poetry install --no-root

# Copiar o restante do código do projeto
COPY . /app

# Adicionar o script de entrada
COPY entrypoint.sh /app/entrypoint.sh
RUN chmod +x /app/entrypoint.sh

# Expor a porta que será usada pela aplicação
EXPOSE 8000

# Comando para iniciar a aplicação
ENTRYPOINT ["/app/entrypoint.sh"]
