"""add data quality column

Revision ID: 63134785b8ad
Revises: d257258a0447
Create Date: 2024-09-18 10:42:20.036884

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '63134785b8ad'
down_revision = 'd257258a0447'
branch_labels = None
depends_on = None

def upgrade():
    op.add_column('raw_data', sa.Column('data_quality', sa.Float))

def downgrade():
    op.drop_column('raw_data', 'data_quality')