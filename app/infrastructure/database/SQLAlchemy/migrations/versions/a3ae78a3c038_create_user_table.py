from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'a3ae78a3c038'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Cria a tabela 'users'
    op.create_table(
        'users',
        sa.Column('id', sa.Integer, primary_key=True, index=True),
        sa.Column('name', sa.String, index=True),
        sa.Column('email', sa.String, unique=True, index=True)
    )

def downgrade():
    # Remove a tabela 'users'
    op.drop_table('users')
