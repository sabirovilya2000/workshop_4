"""add check constraints

Revision ID: xxxxxxxxxxxx
Revises: yyyyyyyyyyyy
Create Date: ...

"""
from alembic import op
import sqlalchemy as sa

revision = 'xxxxxxxxxxxx'  # <-- ОСТАВЬ СВОЕ ЗНАЧЕНИЕ
down_revision = 'yyyyyyyyyyyy'  # <-- ОСТАВЬ СВОЕ ЗНАЧЕНИЕ

def upgrade():
    op.create_check_constraint("ck_users_balance", "users", "balance >= 0")
    op.create_check_constraint("ck_products_stock", "products", "stock >= 0")

def downgrade():
    op.drop_constraint("ck_users_balance", "users", type_="check")
    op.drop_constraint("ck_products_stock", "products", type_="check")