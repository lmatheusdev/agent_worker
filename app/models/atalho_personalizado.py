from datetime import datetime, timezone

from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database.connection import Base

class AtalhoPersonalizado(Base):
    __tablename__ = "atalhos_personalizados"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    colaborador_id: Mapped[int] = mapped_column(
        ForeignKey("colaboradores.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    name: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    link: Mapped[str] = mapped_column(
        String(2048),
        nullable=False
    )

    card: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )