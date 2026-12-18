from pydantic import BaseModel

class LoginRequest(BaseModel):
    nome: str
    senha: str

class UsuarioResponse(BaseModel):
    id: int
    nome: str
    setor: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    usuario: UsuarioResponse