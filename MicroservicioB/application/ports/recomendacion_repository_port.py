from abc import ABC, abstractmethod
from typing import List, Optional
from MicroservicioB.domain.recomendacion import Recomendacion, RecomendacionCreate, RecomendacionUpdate


class RecomendacionRepositoryPort(ABC):
    """Puerto (interfaz) para el repositorio de recomendaciones"""
    
    @abstractmethod
    def create(self, recomendacion: RecomendacionCreate) -> Recomendacion:
        pass
    
    @abstractmethod
    def get_by_id(self, recomendacion_id: int) -> Optional[Recomendacion]:
        pass
    
    @abstractmethod
    def get_all(self) -> List[Recomendacion]:
        pass
    
    @abstractmethod
    def update(self, recomendacion_id: int, recomendacion: RecomendacionUpdate) -> Optional[Recomendacion]:
        pass
    
    @abstractmethod
    def delete(self, recomendacion_id: int) -> bool:
        pass