from getpass import getpass

from sqlalchemy.exc import IntegrityError
from sqlalchemy import func

from database.connection import SessionLocal
from models.colaborador import Colaborador
from services.security import get_password_hash

def cadastrar_colaborador():
    db = SessionLocal()

    SETORES_PERMITIDOS = {
    "agendamento",
    "callcenter",
    "estoque",
    "financeiro",
    "infraestrutura",
    "gestao",
    "rh",
    "wireless"
}

    try:
        print("\n=== CADASTRO DE COLABORADOR ===\n")

        nome = input("Nome do colaborador: ").strip().lower()
        setor = input("Setor: ").strip().lower()

        if setor not in SETORES_PERMITIDOS:
            print("\nErro: setor inválido.")
            print("Setores disponíveis:")

            for setor_disponivel in sorted(SETORES_PERMITIDOS):
                print(f"- {setor_disponivel}")

            return

        if not nome or not setor:
            print("\nErro: nome e setor são obrigatórios.")
            return

        if len(nome) > 120:
            print("\nErro: o nome deve ter no máximo 120 caracteres.")
            return

        colaborador_existente = (
            db.query(Colaborador)
            .filter(func.lower(Colaborador.nome) == nome)
            .first()
        )

        if colaborador_existente:
            print("\nErro: já existe um colaborador com esse nome.")
            return

        senha = input("Senha: ")
        confirmar_senha = input("Confirme a senha: ")

        if senha != confirmar_senha:
            print("\nErro: as senhas não coincidem.")
            return

        if len(senha) < 8:
            print("\nErro: a senha deve possuir pelo menos 8 caracteres.")
            return

        if len(senha.encode("utf-8")) > 72:
            print("\nErro: a senha excede o limite de 72 bytes do bcrypt.")
            return

        senha_hash = get_password_hash(senha)

        novo_colaborador = Colaborador(
            nome=nome,
            senha_hash=senha_hash,
            setor=setor,
            ativo=True
        )

        db.add(novo_colaborador)
        db.commit()
        db.refresh(novo_colaborador)

        print("\nColaborador cadastrado com sucesso!")
        print(f"ID: {novo_colaborador.id}")
        print(f"Nome: {novo_colaborador.nome}")
        print(f"Setor: {novo_colaborador.setor}")

    except IntegrityError as erro:
        db.rollback()

        print("\n=== ERRO DE INTEGRIDADE ===")
        print(f"Detalhes: {erro.orig}")

    except Exception as erro:
        db.rollback()
        print(f"\nErro ao cadastrar colaborador: {erro}")

    finally:
        db.close()


if __name__ == "__main__":
    cadastrar_colaborador()