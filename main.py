#!/usr/bin/env python3
"""
Sistema Netflix - Arquitectura Hexagonal
Microservicios de Catálogo y Recomendaciones
"""
import multiprocessing
import uvicorn
import sys


def run_microservicio_a():
    """Iniciar Microservicio A - Catálogo en puerto 3001"""
    try:
        uvicorn.run(
            "MicroservicioA.infraestructura.api.catalogo_api:app",
            host="127.0.0.1",
            port=3001,
            reload=True
        )
    except Exception as e:
        print(f"Error al iniciar Microservicio A: {e}")
        sys.exit(1)


def run_microservicio_b():
    """Iniciar Microservicio B - Recomendaciones en puerto 3002"""
    try:
        uvicorn.run(
            "MicroservicioB.infraestructura.api.recomendaciones_api:app",
            host="127.0.0.1",
            port=3002,
            reload=True
        )
    except Exception as e:
        print(f"Error al iniciar Microservicio B: {e}")
        sys.exit(1)


if __name__ == "__main__":
    print("\n" + "="*70)
    print("NETFLIX - SISTEMA DE MICROSERVICIOS".center(70))
    print("Arquitectura Hexagonal".center(70))
    print("="*70 + "\n")
    
    proceso_a = multiprocessing.Process(target=run_microservicio_a, name="MicroservicioA")
    proceso_b = multiprocessing.Process(target=run_microservicio_b, name="MicroservicioB")
    
    try:
        print(" Iniciando microservicios...\n")
        
        proceso_a.start()
        print("Microservicio A (Catálogo) iniciado en puerto 3001")
        
        proceso_b.start()
        print("Microservicio B (Recomendaciones) iniciado en puerto 3002")
        
        print("\n" + "-"*70)
        print(" MICROSERVICIOS ACTIVOS:")
        print("-"*70)
        print("Microservicio A - Catálogo y Reproducción:")
        print("      • URL: http://localhost:3001")
        print("      • Documentación: http://localhost:3001/docs")
        print("      • Funciones: perfiles, idioma, calidad")
        print()
        print("Microservicio B - Recomendaciones y Pagos:")
        print("      • URL: http://localhost:3002")
        print("      • Documentación: http://localhost:3002/docs")
        print("      • Funciones: metodoPago, historialFacturas, fechaPago, miLista")
        print("-"*70)
        print("\nPresiona Ctrl+C para detener los microservicios\n")
        
        proceso_a.join()
        proceso_b.join()
        
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print("DETENIENDO MICROSERVICIOS...".center(70))
        print("="*70 + "\n")
        
        if proceso_a.is_alive():
            proceso_a.terminate()
            print("Microservicio A detenido")
            
        if proceso_b.is_alive():
            proceso_b.terminate()
            print("Microservicio B detenido")
        
        proceso_a.join()
        proceso_b.join()
        
        print("\n" + "="*70)
        print("SISTEMA DETENIDO CORRECTAMENTE".center(70))
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n Error inesperado: {e}\n")
        if proceso_a.is_alive():
            proceso_a.terminate()
        if proceso_b.is_alive():
            proceso_b.terminate()
        sys.exit(1)