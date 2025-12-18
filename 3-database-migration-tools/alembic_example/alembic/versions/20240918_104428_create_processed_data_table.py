"""create processed data table

Revision ID: 1a37b224d3e0
Revises: 63134785b8ad
Create Date: 2024-09-18 10:44:28.718161

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '1a37b224d3e0'
down_revision = '63134785b8ad'
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'processed_data',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('raw_data_id', sa.Integer, sa.ForeignKey('raw_data.id')),
        sa.Column('processed_content', sa.String),
        sa.Column('processing_timestamp', sa.DateTime)
    )

def downgrade():
    op.drop_table('processed_data')