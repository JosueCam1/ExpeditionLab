from sqlmodel import select
from fastapi import APIRouter, HTTPException, status
from db import SessionDep
from models import Usuario, UsuarioCreate, UsuarioResponse
import bcrypt

router = APIRouter(prefix="/usuarios", tags=["usuarios"])

def hash_password(password: str) -> str:
    """Hashear contraseña con bcrypt"""
    # Limitar a 72 bytes (máximo de bcrypt)
    password_bytes = password.encode('utf-8')[:72]
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password_bytes, salt).decode('utf-8')

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verificar contraseña"""
    plain_bytes = plain_password.encode('utf-8')[:72]
    hashed_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(plain_bytes, hashed_bytes)

@router.post("/registro", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def registrar_usuario(usuario_data: UsuarioCreate, session: SessionDep):
    # Validar longitud de contraseña
    if len(usuario_data.password) > 72:
        raise HTTPException(status_code=400, detail="La contraseña no puede tener más de 72 caracteres")
    
    # Verificar si ya existe el email o username
    existe = session.exec(
        select(Usuario).where(
            (Usuario.email == usuario_data.email) | 
            (Usuario.username == usuario_data.username)
        )
    ).first()
    
    if existe:
        raise HTTPException(status_code=400, detail="Email o username ya registrado")
    
    # Crear usuario con contraseña hasheada
    usuario = Usuario(
        email=usuario_data.email,
        username=usuario_data.username,
        password_hash=hash_password(usuario_data.password)
    )
    
    session.add(usuario)
    session.commit()
    session.refresh(usuario)
    
    # Asegurar que el ID no es None antes de retornar
    if usuario.id is None:
        raise HTTPException(status_code=500, detail="Error al crear usuario")
    
    return usuario

@router.get("/{usuario_id}", response_model=UsuarioResponse)
def get_usuario(usuario_id: int, session: SessionDep):
    usuario = session.get(Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    if usuario.id is None:
        raise HTTPException(status_code=500, detail="Error interno")
    
    return usuario