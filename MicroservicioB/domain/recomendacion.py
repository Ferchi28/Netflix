from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date


class Recomendacion(BaseModel):
    """Entidad de dominio: Recomendaciones y Pagos de Netflix"""
    id: Optional[int] = None
    usuario: str = Field(..., min_length=1, max_length=100)
    metodo_pago_predeterminado: str = Field(..., min_length=1, max_length=100)
    historial_facturas: str = Field(..., min_length=1, max_length=500)
    fecha_proximo_pago: date
    mi_lista: str = Field(default="", max_length=1000)  # Lista de contenidos separados por comas
    fecha_creacion: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class RecomendacionCreate(BaseModel):
    """DTO para crear recomendación/usuario"""
    usuario: str = Field(..., min_length=1, max_length=100)
    metodo_pago_predeterminado: str = Field(..., min_length=1, max_length=100)
    historial_facturas: str = Field(..., min_length=1, max_length=500)
    fecha_proximo_pago: date
    mi_lista: Optional[str] = Field(default="", max_length=1000)


class RecomendacionUpdate(BaseModel):
    """DTO para actualizar recomendación"""
    usuario: Optional[str] = Field(None, min_length=1, max_length=100)
    metodo_pago_predeterminado: Optional[str] = Field(None, min_length=1, max_length=100)
    historial_facturas: Optional[str] = Field(None, min_length=1, max_length=500)
    fecha_proximo_pago: Optional[date] = None
    mi_lista: Optional[str] = Field(None, max_length=1000)