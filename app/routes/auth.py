from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from database.connection import get_db
from models.colaborador import Colaborador

from dependencies.auth import get_current_user
from schemas.auth import UsuarioResponse

from schemas.auth import LoginRequest, LoginResponse
from services.security import (
    verify_password,
    create_access_token
)

router = APIRouter()

@router.post(
    "/auth/login",
    response_model=LoginResponse
)
def login(
    dados: LoginRequest,
    db: Session = Depends(get_db)
):

    colaborador = (
        db.query(Colaborador)
        .filter(
            func.lower(Colaborador.nome) == dados.nome.strip().lower()
        )
        .first()
    )

    if not colaborador:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nome ou senha incorretos."
        )

    if not colaborador.ativo:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Acesso desativado. Procure o administrador."
        )

    if not verify_password(
        dados.senha,
        colaborador.senha_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nome ou senha incorretos."
        )

    token = create_access_token({
        "sub": str(colaborador.id)
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "usuario": {
            "id": colaborador.id,
            "nome": colaborador.nome,
            "setor": colaborador.setor
        }
    }

@router.get(
    "/auth/me",
    response_model=UsuarioResponse
)
def get_me(
    usuario: Colaborador = Depends(get_current_user)
):
    return usuario