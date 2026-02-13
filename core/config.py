from sqlalchemy import create_engine, Column, Integer, String, Date, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# Base para los modelos ORM
Base = declarative_base()

engine = create_engine('sqlite:///./netflix.db', connect_args={"check_same_thread": False})

# Sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# Modelos ORM para la Base de Datos
class ContenidoORM(Base):
    """Modelo ORM para Contenido (Microservicio A)"""
    __tablename__ = "contenidos"
    
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False)
    perfil = Column(String(100), nullable=False)
    idioma = Column(String(50), nullable=False)
    calidad = Column(String(20), nullable=False)
    tipo = Column(String(50), default="pelicula")
    fecha_agregado = Column(DateTime, default=datetime.utcnow)


class RecomendacionORM(Base):
    """Modelo ORM para Recomendación/Usuario (Microservicio B)"""
    __tablename__ = "recomendaciones"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario = Column(String(100), nullable=False, unique=True)
    metodo_pago_predeterminado = Column(String(100), nullable=False)
    historial_facturas = Column(String(500), nullable=False)
    fecha_proximo_pago = Column(Date, nullable=False)
    mi_lista = Column(String(1000), default="")
    fecha_creacion = Column(DateTime, default=datetime.utcnow)


# Variable global para controlar si ya se inicializó
_db_initialized = False


# Crear las tablas en la base de datos
def init_db():
    """
    Inicializar la base de datos creando todas las tablas.
    Solo se ejecuta una vez para evitar conflictos.
    """
    global _db_initialized
    
    if _db_initialized:
        return
    
    try:
        Base.metadata.create_all(bind=engine)
        _db_initialized = True
    except Exception as e:
        # Si falla (porque las tablas ya existen), simplemente continúa
        _db_initialized = True
        pass


# Dependency para obtener la sesión de base de datos
def get_db():
    """
    Dependency que proporciona una sesión de base de datos.
    Se cierra automáticamente después de cada request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()