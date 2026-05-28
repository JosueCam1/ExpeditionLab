from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import usuarios, auth, giras, favoritos
from db import create_all_table
import os

app = FastAPI(title="Giras Univ API", version="1.0.0", lifespan=create_all_table)

# Configurar CORS para producción
FRONTEND_URL = os.environ.get("FRONTEND_URL", "https://tusitio.onrender.com")  # Cambiar después

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",      # desarrollo local
        "http://127.0.0.1:5500",
        FRONTEND_URL,                  # producción
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios.router)
app.include_router(auth.router)
app.include_router(giras.router)
app.include_router(favoritos.router)

@app.get("/")
def root():
    return {"message": "API Giras Univ", "version": "1.0.0", "status": "online"}

@app.get("/health")
def health():
    return {"status": "ok"}