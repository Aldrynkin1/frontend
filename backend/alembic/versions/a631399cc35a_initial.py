"""initial

Revision ID: a631399cc35a
Revises: 754e2cd501ea
Create Date: 2026-12-01 19:26:02.952028

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a631399cc35a'
down_revision: Union[str, Sequence[str], None] = '754e2cd501ea'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
