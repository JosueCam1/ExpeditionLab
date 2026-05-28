from fastapi import APIRouter, HTTPException
from sqlmodel import select
from db import SessionDep
from models import Gira, GiraResponse

router = APIRouter(prefix="/giras", tags=["giras"])

@router.get("/", response_model=list[GiraResponse])
def listar_giras(session: SessionDep):
    giras = session.exec(select(Gira)).all()
    return giras

@router.get("/{gira_id}", response_model=GiraResponse)
def obtener_gira(gira_id: int, session: SessionDep):
    gira = session.get(Gira, gira_id)
    if not gira:
        raise HTTPException(status_code=404, detail="Gira no encontrada")
    return gira

@router.get("/slug/{slug}", response_model=GiraResponse)
def obtener_gira_por_slug(slug: str, session: SessionDep):
    gira = session.exec(select(Gira).where(Gira.slug == slug)).first()
    if not gira:
        raise HTTPException(status_code=404, detail="Gira no encontrada")
    return gira