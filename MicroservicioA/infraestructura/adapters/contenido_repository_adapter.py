from typing import List, Optional
from sqlalchemy.orm import Session
from MicroservicioA.application.ports.contenido_repository_port import ContenidoRepositoryPort
from MicroservicioA.domain.contenido import Contenido, ContenidoCreate, ContenidoUpdate
from core.config import ContenidoORM


class ContenidoRepositoryAdapter(ContenidoRepositoryPort):
    """Adaptador del repositorio de contenido usando SQLAlchemy"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, contenido: ContenidoCreate) -> Contenido:
        db_contenido = ContenidoORM(**contenido.model_dump())
        self.db.add(db_contenido)
        self.db.commit()
        self.db.refresh(db_contenido)
        return Contenido.model_validate(db_contenido)
    
    def get_by_id(self, contenido_id: int) -> Optional[Contenido]:
        db_contenido = self.db.query(ContenidoORM).filter(ContenidoORM.id == contenido_id).first()
        if db_contenido:
            return Contenido.model_validate(db_contenido)
        return None
    
    def get_all(self) -> List[Contenido]:
        db_contenidos = self.db.query(ContenidoORM).all()
        return [Contenido.model_validate(c) for c in db_contenidos]
    
    def update(self, contenido_id: int, contenido: ContenidoUpdate) -> Optional[Contenido]:
        db_contenido = self.db.query(ContenidoORM).filter(ContenidoORM.id == contenido_id).first()
        if not db_contenido:
            return None
        
        update_data = contenido.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_contenido, key, value)
        
        self.db.commit()
        self.db.refresh(db_contenido)
        return Contenido.model_validate(db_contenido)
    
    def delete(self, contenido_id: int) -> bool:
        db_contenido = self.db.query(ContenidoORM).filter(ContenidoORM.id == contenido_id).first()
        if not db_contenido:
            return False
        
        self.db.delete(db_contenido)
        self.db.commit()
        return True