import uuid
from datetime import datetime

from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy.sql import func

from src.core.extensions import db

class User(db.Model):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        db.UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
        )
    email: Mapped[str] = mapped_column(
        db.String(255),
        nullable=False
    )
    password_hash: Mapped[str] = mapped_column(
        db.String(255),
        nullable=False
    )
    is_active: Mapped[bool] = mapped_column(
        default=True
    )
    is_verified: Mapped[bool] = mapped_column(
        default=False
    )
    created_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True),
        server_default=func.now()
    )

    modified_at: Mapped[datetime] = mapped_column(
        db.DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

