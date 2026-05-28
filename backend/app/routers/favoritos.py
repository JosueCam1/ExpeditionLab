from fastapi import APIRouter, HTTPException, status
from sqlmodel import select
from db import SessionDep
from models import Favorito, Gira

router = APIRouter(prefix="/favoritos", tags=["favoritos"])

@router.post("/usuario/{usuario_id}/gira/{gira_id}", status_code=status.HTTP_201_CREATED)
def guardar_favorito(usuario_id: int, gira_id: int, session: SessionDep):
    # Verificar si existe el usuario
    from models import Usuario
    usuario = session.get(Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    # Verificar si existe la gira
    gira = session.get(Gira, gira_id)
    if not gira:
        raise HTTPException(status_code=404, detail="Gira no encontrada")
    
    # Verificar si ya está guardado
    existe = session.exec(
        select(Favorito).where(
            (Favorito.usuario_id == usuario_id) & 
            (Favorito.gira_id == gira_id)
        )
    ).first()
    
    if existe:
        raise HTTPException(status_code=400, detail="Ya tienes esta gira guardada")
    
    # Guardar favorito
    favorito = Favorito(usuario_id=usuario_id, gira_id=gira_id)
    session.add(favorito)
    session.commit()
    session.refresh(favorito)
    
    return {"message": "Gira guardada en favoritos", "favorito_id": favorito.id}

@router.delete("/{favorito_id}", status_code=status.HTTP_200_OK)
def eliminar_favorito(favorito_id: int, session: SessionDep):
    favorito = session.get(Favorito, favorito_id)
    if not favorito:
        raise HTTPException(status_code=404, detail="Favorito no encontrado")
    
    session.delete(favorito)
    session.commit()
    
    return {"message": "Favorito eliminado"}

@router.get("/usuario/{usuario_id}")
def listar_favoritos(usuario_id: int, session: SessionDep):
    # Verificar si existe el usuario
    from models import Usuario
    usuario = session.get(Usuario, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    
    favoritos = session.exec(
        select(Favorito).where(Favorito.usuario_id == usuario_id)
    ).all()
    
    resultado = []
    for fav in favoritos:
        gira = session.get(Gira, fav.gira_id)
        if gira:
            resultado.append({
                "favorito_id": fav.id,
                "gira": {
                    "id": gira.id,
                    "slug": gira.slug,
                    "semestre": gira.semestre,
                    "titulo": gira.titulo,
                    "nombre": gira.nombre,
                    "descripcion": gira.descripcion,
                    "imagen": gira.imagen,
                    "precio": gira.precio
                },
                "fecha_guardado": fav.fecha_guardado
            })
    
    return resultado