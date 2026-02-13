from abc import ABC, abstractmethod
from typing import List, Optional
from MicroservicioA.domain.contenido import Contenido, ContenidoCreate, ContenidoUpdate


class ContenidoRepositoryPort(ABC):
    """Puerto (interfaz) para el repositorio de contenido"""
    
    @abstractmethod
    def create(self, contenido: ContenidoCreate) -> Contenido:
        pass
    
    @abstractmethod
    def get_by_id(self, contenido_id: int) -> Optional[Contenido]:
        pass
    
    @abstractmethod
    def get_all(self) -> List[Contenido]:
        pass
    
    @abstractmethod
    def update(self, contenido_id: int, contenido: ContenidoUpdate) -> Optional[Contenido]:
        pass
    
    @abstractmethod
    def delete(self, contenido_id: int) -> bool:
        pass