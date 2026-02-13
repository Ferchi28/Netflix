from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Contenido(BaseModel):
    """Entidad de dominio: Contenido de Netflix"""
    id: Optional[int] = None
    titulo: str = Field(..., min_length=1, max_length=200)
    perfil: str = Field(..., min_length=1, max_length=100)
    idioma: str = Field(..., min_length=2, max_length=50)
    calidad: str = Field(..., min_length=2, max_length=20)
    tipo: str = Field(default="pelicula", max_length=50)  # pelicula, serie
    fecha_agregado: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class ContenidoCreate(BaseModel):
    """DTO para crear contenido"""
    titulo: str = Field(..., min_length=1, max_length=200)
    perfil: str = Field(..., min_length=1, max_length=100)
    idioma: str = Field(..., min_length=2, max_length=50)
    calidad: str = Field(..., min_length=2, max_length=20)
    tipo: Optional[str] = Field(default="pelicula", max_length=50)


class ContenidoUpdate(BaseModel):
    """DTO para actualizar contenido"""
    titulo: Optional[str] = Field(None, min_length=1, max_length=200)
    perfil: Optional[str] = Field(None, min_length=1, max_length=100)
    idioma: Optional[str] = Field(None, min_length=2, max_length=50)
    calidad: Optional[str] = Field(None, min_length=2, max_length=20)
    tipo: Optional[str] = Field(None, max_length=50)