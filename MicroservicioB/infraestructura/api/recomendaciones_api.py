from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from core.config import get_db, init_db
from MicroservicioB.domain.recomendacion import Recomendacion, RecomendacionCreate, RecomendacionUpdate
from MicroservicioB.infraestructura.adapters.recomendacion_repository_adapter import RecomendacionRepositoryAdapter

app = FastAPI(
    title="Microservicio B - Recomendaciones y Pagos Netflix",
    description="API REST para recomendaciones, Mi Lista y pagos - Puerto 3002",
    version="1.0.0"
)

init_db()


@app.get("/")
def root():
    return {
        "message": "Microservicio B - Recomendaciones y Pagos",
        "version": "1.0.0",
        "puerto": 3002,
        "funciones": ["metodoPagoPredeterminado", "historialFacturas", "fechaProximoPago", "miLista"]
    }


@app.post("/usuario/", response_model=Recomendacion, status_code=201)
def crear_usuario(recomendacion: RecomendacionCreate, db: Session = Depends(get_db)):
    """Crear usuario con método de pago, historial y Mi Lista"""
    try:
        repository = RecomendacionRepositoryAdapter(db)
        return repository.create(recomendacion)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/usuario/", response_model=List[Recomendacion])
def obtener_usuarios(db: Session = Depends(get_db)):
    """Obtener todos los usuarios"""
    repository = RecomendacionRepositoryAdapter(db)
    return repository.get_all()


@app.get("/usuario/{usuario_id}", response_model=Recomendacion)
def obtener_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Obtener información de usuario (pagos y Mi Lista)"""
    repository = RecomendacionRepositoryAdapter(db)
    usuario = repository.get_by_id(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


@app.put("/usuario/{usuario_id}", response_model=Recomendacion)
def actualizar_usuario(usuario_id: int, recomendacion: RecomendacionUpdate, db: Session = Depends(get_db)):
    """Actualizar método de pago, historial o Mi Lista"""
    repository = RecomendacionRepositoryAdapter(db)
    usuario_actualizado = repository.update(usuario_id, recomendacion)
    if not usuario_actualizado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario_actualizado


@app.delete("/usuario/{usuario_id}", status_code=204)
def eliminar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Eliminar usuario"""
    repository = RecomendacionRepositoryAdapter(db)
    eliminado = repository.delete(usuario_id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return None


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=3002)