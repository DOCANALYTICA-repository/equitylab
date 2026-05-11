"""Complete baseline schema for Supabase (PostgreSQL) migration.

Revision ID: 8104e491983c
Revises: 
Create Date: 2026-05-11 21:29:04.014507

This revision creates the full EquityLab schema from scratch, targeting
PostgreSQL (Supabase). It supersedes the prior SQLite-only partial migration.
"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '8104e491983c'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # ------------------------------------------------------------------
    # 1. users
    # ------------------------------------------------------------------
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(length=80), nullable=False),
        sa.Column('email', sa.String(length=120), nullable=True),
        sa.Column('password_hash', sa.String(length=255), nullable=False),
        sa.Column('is_guest', sa.Boolean(), nullable=True, server_default='false'),
        sa.Column('dark_mode', sa.Boolean(), nullable=True, server_default='false'),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=True,
                  server_default=sa.text('now()')),
        sa.Column('last_login', sa.DateTime(timezone=True), nullable=True,
                  server_default=sa.text('now()')),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('username'),
        sa.UniqueConstraint('email'),
    )
    op.create_index('ix_users_username', 'users', ['username'], unique=True)

    # ------------------------------------------------------------------
    # 2. user_progress
    # ------------------------------------------------------------------
    op.create_table(
        'user_progress',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('analyses_run', sa.Integer(), nullable=True, server_default='0'),
        sa.Column('sections_visited', sa.Text(), nullable=True, server_default="'[]'"),
        sa.Column('quiz_total_attempts', sa.Integer(), nullable=True, server_default='0'),
        sa.Column('quiz_correct_answers', sa.Integer(), nullable=True, server_default='0'),
        sa.Column('last_updated', sa.DateTime(timezone=True), nullable=True,
                  server_default=sa.text('now()')),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('user_id'),
    )

    # ------------------------------------------------------------------
    # 3. analysis_history
    # ------------------------------------------------------------------
    op.create_table(
        'analysis_history',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('ticker', sa.String(length=10), nullable=False),
        sa.Column('company_name', sa.String(length=200), nullable=True),
        sa.Column('learning_mode', sa.String(length=50), nullable=True,
                  server_default="'guided'"),
        sa.Column('analysis_status', sa.String(length=50), nullable=True,
                  server_default="'complete'"),
        sa.Column('analysis_snapshot', sa.Text(), nullable=True),
        sa.Column('run_at', sa.DateTime(timezone=True), nullable=True,
                  server_default=sa.text('now()')),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
    )

    # ------------------------------------------------------------------
    # 4. quiz_attempts
    # ------------------------------------------------------------------
    op.create_table(
        'quiz_attempts',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('section', sa.String(length=50), nullable=False),
        sa.Column('question_key', sa.String(length=100), nullable=False),
        sa.Column('selected_answer', sa.Integer(), nullable=False),
        sa.Column('is_correct', sa.Boolean(), nullable=False),
        sa.Column('attempted_at', sa.DateTime(timezone=True), nullable=True,
                  server_default=sa.text('now()')),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
    )


def downgrade():
    op.drop_table('quiz_attempts')
    op.drop_table('analysis_history')
    op.drop_table('user_progress')
    op.drop_index('ix_users_username', table_name='users')
    op.drop_table('users')
