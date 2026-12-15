# from dotenv import load_dotenv
# import os
# from datetime import datetime, timedelta
# import bcrypt
# from jose import JWTError, jwt

# load_dotenv()

# SECRET_KEY = os.getenv("SECRET_KEY")
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 8  


# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     """Verifica se a senha em texto plano corresponde ao hash informado."""
#     password_bytes = plain_password.encode("utf-8")
#     hash_bytes = hashed_password.encode("utf-8")
#     return bcrypt.checkpw(password_bytes, hash_bytes)

# def get_password_hash(password: str) -> str:
#     """Gera o salt e cria o hash bcrypt da senha."""
#     password_bytes = password.encode("utf-8")
#     salt = bcrypt.gensalt()
#     hashed = bcrypt.hashpw(password_bytes, salt)
#     return hashed.decode("utf-8")


# def create_access_token(data: dict) -> str:
#     """Cria o JWT de acesso com tempo de expiração."""
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})
#     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)