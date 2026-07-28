"""insert default roles

Revision ID: c7428404906d
Revises: 6690229d4363
Create Date: 2026-07-27 21:16:13.219732

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from datetime import datetime

# revision identifiers, used by Alembic.
revision: str = 'c7428404906d'
down_revision: Union[str, Sequence[str], None] = '6690229d4363'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    agora = datetime.utcnow()

    op.bulk_insert(
        sa.table(
            "roles",
            sa.column("name", sa.String),
            sa.column("created_at", sa.DateTime)
        ),
        [
            {
                "name": "ADMIN",
                "created_at": agora
            },
            {
                "name": "SELLER",
                "created_at": agora
            },
            {
                "name": "CUSTOMER",
                "created_at": agora
            },
        ]
    )

def downgrade() -> None:
    op.execute(
        """
        DELETE FROM roles
        WHERE name IN ('ADMIN', 'SELLER', 'CUSTOMER')
        """
    )
