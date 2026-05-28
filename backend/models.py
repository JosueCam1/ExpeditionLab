from sqlmodel import Field, SQLModel, Relationship
from datetime import datetime
from typing import Optional, List

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    username: str = Field(unique=True, index=True)
    password_hash: str
    fecha_registro: datetime = Field(default_factory=datetime.now)
    
    favoritos: List["Favorito"] = Relationship(back_populates="usuario")

class Gira(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    slug: str = Field(unique=True, index=True)
    semestre: int
    titulo: str
    nombre: str
    descripcion: str
    itinerario: str
    imagen: str
    precio: int
    fecha_abono1: str
    fecha_abono2: str
    abono_inicial: int
    abono1: int
    abono2: int
    mapa_url: str
    
    favoritos: List["Favorito"] = Relationship(back_populates="gira")

class Favorito(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    usuario_id: int = Field(foreign_key="usuario.id")
    gira_id: int = Field(foreign_key="gira.id")
    fecha_guardado: datetime = Field(default_factory=datetime.now)
    
    usuario: Optional[Usuario] = Relationship(back_populates="favoritos")
    gira: Optional[Gira] = Relationship(back_populates="favoritos")

# ========== SCHEMAS (Modelos para respuestas de API) ==========

class UsuarioCreate(SQLModel):
    email: str
    username: str
    password: str

class UsuarioResponse(SQLModel):
    id: int
    email: str
    username: str
    fecha_registro: datetime

class LoginRequest(SQLModel):
    email: str
    password: str

class LoginResponse(SQLModel):
    token: str
    usuario_id: int
    username: str
    email: str

# Schema para GiraResponse (necesario para giras.py)
class GiraResponse(SQLModel):
    id: int
    slug: str
    semestre: int
    titulo: str
    nombre: str
    descripcion: str
    itinerario: str
    imagen: str
    precio: int
    fecha_abono1: str
    fecha_abono2: str
    abono_inicial: int
    abono1: int
    abono2: int
    mapa_url: str

# Schema para FavoritoResponse
class FavoritoResponse(SQLModel):
    id: int
    usuario_id: int
    gira_id: int
    fecha_guardado: datetime