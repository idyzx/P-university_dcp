# EST/main.py
"""
Ejecutable principal del paquete EST.
Crea una universidad, agrega cursos y estudiantes, inscribe y asigna notas,
luego muestra reportes. No usa input() para facilitar pruebas.
"""

from .university import University
from .student import Student
from .course import Course

def crear_universidad_demo():
    uni = University("Universidad de la Práctica")

    # Agregar cursos (lista y slicing para practicar)
    cursos = [
        Course("MATH101", "Matemáticas I", 5),
        Course("PROG202", "Programación Intermedia", 4),
        Course("STAT301", "Estadística", 3)
    ]
    i = 0
    while i < len(cursos):
        uni.agregar_curso(cursos[i])
        i += 1

    # Agregar estudiantes
    est1 = Student(1001, "Ana")
    est2 = Student(1002, "Diego")
    est3 = Student(1003, "María")
    uni.agregar_estudiante(est1)
    uni.agregar_estudiante(est2)
    uni.agregar_estudiante(est3)

    # Inscripciones (sin input)
    uni.inscribir_estudiante(1001, "MATH101")
    uni.inscribir_estudiante(1001, "PROG202")
    uni.inscribir_estudiante(1002, "PROG202")
    uni.inscribir_estudiante(1003, "STAT301")

    # Asignar notas
    uni.asignar_nota(1001, "MATH101", 85.0)
    uni.asignar_nota(1001, "PROG202", 78.5)
    uni.asignar_nota(1002, "PROG202", 59.9)
    uni.asignar_nota(1003, "STAT301", 92.3)

    return uni

def main():
    uni = crear_universidad_demo()

    # reporte general
    uni.reporte_general()

    # mejores estudiantes
    top = uni.mejores_estudiantes(2)
    print("\nTop 2 estudiantes:")
    for nombre, prom in top:
        print(f"{nombre} -> {prom:.2f}")

    # demo bits
    uni.demo_bits(6, 3)

    # demo invertir id (método de la clase Student)
    s = uni.buscar_estudiante(1002)
    if s:
        print(f"\nID original de {s.nombre}: {s.id_estudiante}, invertido: {s.invertir_id()}")

if __name__ == "__main__":
    main()
    