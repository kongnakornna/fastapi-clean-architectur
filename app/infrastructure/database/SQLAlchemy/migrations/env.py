import os
from logging.config import fileConfig
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from alembic import context
from dotenv import load_dotenv

load_dotenv()


# Carregar configurações do banco de dados  docker
SQLALCHEMY_DATABASE_URL = f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@db/{os.getenv('POSTGRES_DB')}"
# Configura o engine e a base
engine = create_engine(SQLALCHEMY_DATABASE_URL)
Base = declarative_base()

# Configurar o logging
config = context.config
fileConfig(config.config_file_name, disable_existing_loggers=False)

# Importar seus modelos para garantir que eles sejam incluídos na migração
# Exemplo: from app.models import User

target_metadata = Base.metadata

def run_migrations_offline():
    """Executar migrações em modo offline."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True, dialect_opts={"paramstyle": "named"})

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    """Executar migrações em modo online."""
    connectable = engine

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()





# Carregar configurações do banco de dados
# SQLALCHEMY_DATABASE_URL = f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@db/{os.getenv('POSTGRES_DB')}"