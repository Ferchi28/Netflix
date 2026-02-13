from typing import List, Optional
from sqlalchemy.orm import Session
from MicroservicioB.application.ports.recomendacion_repository_port import RecomendacionRepositoryPort
from MicroservicioB.domain.recomendacion import Recomendacion, RecomendacionCreate, RecomendacionUpdate
from core.config import RecomendacionORM


class RecomendacionRepositoryAdapter(RecomendacionRepositoryPort):
    """Adaptador del repositorio de recomendaciones usando SQLAlchemy"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, recomendacion: RecomendacionCreate) -> Recomendacion:
        db_recomendacion = RecomendacionORM(**recomendacion.model_dump())
        self.db.add(db_recomendacion)
        self.db.commit()
        self.db.refresh(db_recomendacion)
        return Recomendacion.model_validate(db_recomendacion)
    
    def get_by_id(self, recomendacion_id: int) -> Optional[Recomendacion]:
        db_recomendacion = self.db.query(RecomendacionORM).filter(RecomendacionORM.id == recomendacion_id).first()
        if db_recomendacion:
            return Recomendacion.model_validate(db_recomendacion)
        return None
    
    def get_all(self) -> List[Recomendacion]:
        db_recomendaciones = self.db.query(RecomendacionORM).all()
        return [Recomendacion.model_validate(r) for r in db_recomendaciones]
    
    def update(self, recomendacion_id: int, recomendacion: RecomendacionUpdate) -> Optional[Recomendacion]:
        db_recomendacion = self.db.query(RecomendacionORM).filter(RecomendacionORM.id == recomendacion_id).first()
        if not db_recomendacion:
            return None
        
        update_data = recomendacion.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_recomendacion, key, value)
        
        self.db.commit()
        self.db.refresh(db_recomendacion)
        return Recomendacion.model_validate(db_recomendacion)
    
    def delete(self, recomendacion_id: int) -> bool:
        db_recomendacion = self.db.query(RecomendacionORM).filter(RecomendacionORM.id == recomendacion_id).first()
        if not db_recomendacion:
            return False
        
        self.db.delete(db_recomendacion)
        self.db.commit()
        return True