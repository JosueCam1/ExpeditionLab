from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import select
from datetime import datetime, timedelta
from jose import JWTError, jwt
from db import SessionDep
from models import Usuario, LoginRequest, LoginResponse
import bcrypt
import os
from dotenv import load_dotenv
from typing import Dict, Any

load_dotenv()

router = APIRouter(prefix="/auth", tags=["auth"])
security = HTTPBearer()

SECRET_KEY = os.getenv("SECRET_KEY", "mi-clave-secreta-giras-univ-2024")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_bytes = plain_password.encode('utf-8')[:72]
    hashed_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(plain_bytes, hashed_bytes)

def crear_token(usuario_id: int, username: str, email: str) -> str:
    expira = datetime.utcnow() + timedelta(days=7)
    return jwt.encode(
        {"sub": str(usuario_id), "username": username, "email": email, "exp": expira},
        SECRET_KEY,
        algorithm=ALGORITHM
    )

def verificar_token(token: str) -> Dict[str, Any]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload if payload else {}
    except JWTError:
        return {}

# Endpoint principal para login (recibe JSON en el body)
@router.post("/login", response_model=LoginResponse)
def login(login_data: LoginRequest, session: SessionDep):
    # Buscar usuario
    usuario = session.exec(select(Usuario).where(Usuario.email == login_data.email)).first()
    
    if not usuario or not verify_password(login_data.password, usuario.password_hash):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    
    if usuario.id is None:
        raise HTTPException(status_code=500, detail="Error interno")
    
    token = crear_token(usuario.id, usuario.username, usuario.email)
    
    return LoginResponse(
        token=token,
        usuario_id=usuario.id,
        username=usuario.username,
        email=usuario.email
    )

@router.post("/verificar")
def verificar(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = verificar_token(token)
    
    if not payload or "sub" not in payload:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")
    
    return {
        "valido": True,
        "usuario_id": int(payload["sub"]),
        "username": payload.get("username", ""),
        "email": payload.get("email", "")
    }