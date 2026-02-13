from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.config import get_db, init_db
from MicroservicioA.domain.contenido import Contenido, ContenidoCreate, ContenidoUpdate
from MicroservicioA.infraestructura.adapters.contenido_repository_adapter import ContenidoRepositoryAdapter

app = FastAPI(
    title="Microservicio A - Catálogo Netflix",
    description="API REST para catálogo y reproducción de contenido - Puerto 3001",
    version="1.0.0"
)

init_db()


@app.get("/")
def root():
    return {
        "message": "Microservicio A - Catálogo y Reproducción",
        "version": "1.0.0",
        "puerto": 3001,
        "funciones": ["perfiles", "idioma", "calidad"]
    }


@app.post("/contenido/", response_model=Contenido, status_code=201)
def crear_contenido(contenido: ContenidoCreate, db: Session = Depends(get_db)):
    """Agregar contenido al catálogo (perfiles, idioma, calidad)"""
    try:
        repository = ContenidoRepositoryAdapter(db)
        return repository.create(contenido)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/contenido/", response_model=List[Contenido])
def obtener_catalogo(db: Session = Depends(get_db)):
    """Obtener todo el catálogo"""
    repository = ContenidoRepositoryAdapter(db)
    return repository.get_all()


@app.get("/contenido/{contenido_id}", response_model=Contenido)
def obtener_contenido(contenido_id: int, db: Session = Depends(get_db)):
    """Obtener contenido específico"""
    repository = ContenidoRepositoryAdapter(db)
    contenido = repository.get_by_id(contenido_id)
    if not contenido:
        raise HTTPException(status_code=404, detail="Contenido no encontrado")
    return contenido


@app.put("/contenido/{contenido_id}", response_model=Contenido)
def actualizar_contenido(contenido_id: int, contenido: ContenidoUpdate, db: Session = Depends(get_db)):
    """Actualizar perfil, idioma o calidad"""
    repository = ContenidoRepositoryAdapter(db)
    contenido_actualizado = repository.update(contenido_id, contenido)
    if not contenido_actualizado:
        raise HTTPException(status_code=404, detail="Contenido no encontrado")
    return contenido_actualizado


@app.delete("/contenido/{contenido_id}", status_code=204)
def eliminar_contenido(contenido_id: int, db: Session = Depends(get_db)):
    """Eliminar contenido del catálogo"""
    repository = ContenidoRepositoryAdapter(db)
    eliminado = repository.delete(contenido_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Contenido no encontrado")
    return None


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3001)