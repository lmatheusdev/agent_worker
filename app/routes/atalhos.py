
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database.connection import get_db
from models.atalho_personalizado import AtalhoPersonalizado
from models.colaborador import Colaborador
from schemas.atalhos import AtalhoCreate, AtalhoResponse
from dependencies.auth import get_current_user

router = APIRouter(
    prefix="/atalhos",
    tags=["Atalhos personalizados"]
)


@router.post(
    "",
    response_model=AtalhoResponse,
    status_code=status.HTTP_201_CREATED
)
def criar_atalho(
    dados: AtalhoCreate,
    db: Session = Depends(get_db),
    usuario: Colaborador = Depends(get_current_user)
):
    nome = dados.name.strip()
    card = dados.card.strip()

    if not nome or not card:
        raise HTTPException(
            status_code=400,
            detail="Nome e card são obrigatórios."
        )

    novo_atalho = AtalhoPersonalizado(
        name=nome,
        link=str(dados.link),
        card=card,
        colaborador_id=usuario.id
    )

    try:
        db.add(novo_atalho)
        db.commit()
        db.refresh(novo_atalho)

        return novo_atalho

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Erro ao cadastrar atalho."
        )


@router.get(
    "",
    response_model=list[AtalhoResponse]
)
def listar_atalhos(
    db: Session = Depends(get_db),
    usuario: Colaborador = Depends(get_current_user)
):
    atalhos = (
        db.query(AtalhoPersonalizado)
        .filter(
            AtalhoPersonalizado.colaborador_id == usuario.id
        )
        .order_by(AtalhoPersonalizado.created_at.asc())
        .all()
    )

    return atalhos


@router.put(
    "/{atalho_id}",
    response_model=AtalhoResponse
)
def atualizar_atalho(
    atalho_id: int,
    dados: AtalhoCreate,
    db: Session = Depends(get_db),
    usuario: Colaborador = Depends(get_current_user)
):
    atalho = (
        db.query(AtalhoPersonalizado)
        .filter(
            AtalhoPersonalizado.id == atalho_id,
            AtalhoPersonalizado.colaborador_id == usuario.id
        )
        .first()
    )

    if not atalho:
        raise HTTPException(
            status_code=404,
            detail="Atalho não encontrado."
        )

    nome = dados.name.strip()
    card = dados.card.strip()

    if not nome or not card:
        raise HTTPException(
            status_code=400,
            detail="Nome e card são obrigatórios."
        )

    atalho.name = nome
    atalho.link = str(dados.link)
    atalho.card = card

    try:
        db.commit()
        db.refresh(atalho)

        return atalho

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Erro ao atualizar atalho."
        )


@router.delete(
    "/{atalho_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def excluir_atalho(
    atalho_id: int,
    db: Session = Depends(get_db),
    usuario: Colaborador = Depends(get_current_user)
):
    atalho = (
        db.query(AtalhoPersonalizado)
        .filter(
            AtalhoPersonalizado.id == atalho_id,
            AtalhoPersonalizado.colaborador_id == usuario.id
        )
        .first()
    )

    if not atalho:
        raise HTTPException(
            status_code=404,
            detail="Atalho não encontrado."
        )

    try:
        db.delete(atalho)
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Erro ao excluir atalho."
        )
