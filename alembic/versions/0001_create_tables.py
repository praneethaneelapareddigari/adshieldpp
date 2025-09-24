from alembic import op
import sqlalchemy as sa

revision = '0001_create_tables'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'events',
        sa.Column('id', sa.BigInteger, primary_key=True, autoincrement=True),
        sa.Column('event_id', sa.String(50), nullable=False, unique=True),
        sa.Column('timestamp', sa.DateTime, nullable=False),
        sa.Column('ip', sa.String(45), nullable=False),
        sa.Column('user_agent', sa.String(255), nullable=False),
        sa.Column('publisher_id', sa.String(64), nullable=False),
        sa.Column('campaign_id', sa.String(64), nullable=False),
        sa.Column('features', sa.JSON, nullable=False),
    )
    op.create_index('idx_events_ts', 'events', ['timestamp'])

    op.create_table(
        'decisions',
        sa.Column('id', sa.BigInteger, primary_key=True, autoincrement=True),
        sa.Column('event_id', sa.String(50), nullable=False),
        sa.Column('is_fraud', sa.Boolean, nullable=False),
        sa.Column('score', sa.Float, nullable=False),
        sa.Column('reason', sa.String(255), nullable=False),
        sa.Column('created_at', sa.DateTime, nullable=False, server_default=sa.func.now()),
    )
    op.create_index('idx_decisions_event', 'decisions', ['event_id'])

def downgrade():
    op.drop_table('decisions')
    op.drop_index('idx_events_ts', table_name='events')
    op.drop_table('events')
