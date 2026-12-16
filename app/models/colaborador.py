
from datetime import datetime, timezone

from sqlalchemy import String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from database.connection import Base


class Colaborador(Base):
    __tablename__ = "colaboradores"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    nome: Mapped[str] = mapped_column(
        String(120),
        nullable=False
    )

    # email: Mapped[str] = mapped_column(
    #     String(255),
    #     unique=True,
    #     index=True,
    #     nullable=False
    # )

    senha_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    setor: Mapped[str] = mapped_column(
        String(80),
        nullable=False
    )

    ativo: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
