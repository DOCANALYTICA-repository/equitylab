"""Add micro-learning agile sprint tables and user gamification columns

Revision ID: 6562c15aef0a
Revises: fb40419cb6f6
Create Date: 2026-05-21 14:07:51.180900

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '6562c15aef0a'
down_revision = 'fb40419cb6f6'
branch_labels = None
depends_on = None


def upgrade():
    # 1. Create micro_modules table
    op.create_table('micro_modules',
        sa.Column('id', sa.String(length=50), nullable=False),
        sa.Column('category', sa.String(length=30), nullable=False),
        sa.Column('title', sa.String(length=100), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('difficulty_points', sa.Integer(), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('ix_micro_modules_category', 'micro_modules', ['category'], unique=False)

    # 2. Create learning_sprints table
    op.create_table('learning_sprints',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('sprint_goal', sa.String(length=200), nullable=False),
        sa.Column('duration_days', sa.Integer(), nullable=True),
        sa.Column('started_at', sa.DateTime(), nullable=True),
        sa.Column('ends_at', sa.DateTime(), nullable=False),
        sa.Column('target_velocity', sa.Integer(), nullable=True),
        sa.Column('achieved_velocity', sa.Integer(), nullable=True),
        sa.Column('is_completed', sa.Boolean(), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # 3. Create user_micro_progress table
    op.create_table('user_micro_progress',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('module_id', sa.String(length=50), nullable=False),
        sa.Column('completed_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['module_id'], ['micro_modules.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # 4. Create sprint_backlog_items table
    op.create_table('sprint_backlog_items',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('sprint_id', sa.Integer(), nullable=False),
        sa.Column('module_id', sa.String(length=50), nullable=False),
        sa.Column('status', sa.String(length=20), nullable=True),
        sa.ForeignKeyConstraint(['module_id'], ['micro_modules.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['sprint_id'], ['learning_sprints.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

    # 5. Add gamification columns to users
    op.add_column('users', sa.Column('xp', sa.Integer(), nullable=True))
    op.add_column('users', sa.Column('level', sa.Integer(), nullable=True))

    # 6. Drop deprecated is_guest column
    op.drop_column('users', 'is_guest')


def downgrade():
    # Reverse: drop new columns and tables
    op.add_column('users', sa.Column('is_guest', sa.BOOLEAN(), server_default=sa.text('false'), nullable=True))
    op.drop_column('users', 'level')
    op.drop_column('users', 'xp')

    op.drop_table('sprint_backlog_items')
    op.drop_table('user_micro_progress')
    op.drop_table('learning_sprints')
    op.drop_index('ix_micro_modules_category', table_name='micro_modules')
    op.drop_table('micro_modules')
