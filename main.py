from libro_digital import LibroDigital
from revista_digital import RevistaDigital
from audiolibro import AudioLibro
from curso_virtual import CursoVirtual
from inventario import InventarioBiblioteca

if __name__ == "__main__":
    
    inv = InventarioBiblioteca()

    # Crear objetos
    libro = LibroDigital("L001", "Programación en Python", 25.0, "Guido Van Rossum", 350)
    revista = RevistaDigital("R010", "Tecnología Hoy", 10.0, "2025-A", "científico")
    audio = AudioLibro("A500", "El Principito", 15.0, 180, "Jorge Luna")
    curso = CursoVirtual("C777", "Ciberseguridad Básica", 30.0, "Seguridad", 20)

    # Agregar al inventario
    inv.agregar(libro)
    inv.agregar(revista)
    inv.agregar(audio)
    inv.agregar(curso)

    # Mostrar lista completa
    print("\n<--- Lista Completa --->")
    inv.listar()

    # Mostrar costos individuales
    print("\n<--- Costos Individuales --->")
    for r in inv.recursos:
        print(f"{r.titulo}: ${r.calcular_costo_descarga():.2f}")

    # Reporte final
    inv.generar_reporte()
