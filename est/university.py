# EST/university.py

from .student import Student
from .course import Course

# Umbrales para estado (ejemplo basado en tu material anterior)
APROBADO = 67.5
APLAZADO_MIN = 60.0

class University:
    """
    Universidad que contiene listas de estudiantes y cursos.
    Implementa inscripción, asignación de notas y reportes.
    """
    def __init__(self, nombre):
        self.nombre = nombre
        self.estudiantes = []  # lista de Student
        self.cursos = []       # lista de Course
        self.registro_matriculas = []  # lista de (id_estudiante, curso_id)

    # ---- gestión de cursos y estudiantes ----
    def agregar_estudiante(self, estudiante):
        self.estudiantes.append(estudiante)

    def agregar_curso(self, curso):
        self.cursos.append(curso)

    def buscar_estudiante(self, id_estudiante):
        for s in self.estudiantes:
            if s.id_estudiante == id_estudiante:
                return s
        return None

    def buscar_curso(self, curso_id):
        for c in self.cursos:
            if c.curso_id == curso_id:
                return c
        return None

    # ---- inscripción y notas ----
    def inscribir_estudiante(self, id_estudiante, curso_id):
        est = self.buscar_estudiante(id_estudiante)
        cur = self.buscar_curso(curso_id)
        if est is None or cur is None:
            print("Inscripción fallida — estudiante o curso no encontrado.")
            return False
        est.inscribir(curso_id)
        # registramos la matricula
        self.registro_matriculas.append((id_estudiante, curso_id))
        return True

    def asignar_nota(self, id_estudiante, curso_id, nota):
        # nota debe ser entero o float; asumimos entero por enunciado
        est = self.buscar_estudiante(id_estudiante)
        cur = self.buscar_curso(curso_id)
        if est is None or cur is None:
            print("Asignación de nota fallida — revisa IDs.")
            return False
        # usamos método del estudiante (práctica de llamadas internas)
        est.asignar_nota(curso_id, nota)
        return True

    # ---- reportes ----
    def reporte_general(self):
        print(f"\n=== Reporte Universidad: {self.nombre} ===")
        # mostramos estudiantes y promedios
        for s in self.estudiantes:
            prom = s.promedio()
            estado = self.determinar_estatus(prom)
            print(f"{s} -> Promedio: {prom:.2f} | Estado: {estado}")

    def reporte_curso(self, curso_id):
        curso = self.buscar_curso(curso_id)
        if curso is None:
            print("Curso no encontrado.")
            return
        print(f"\n--- Reporte del curso: {curso} ---")
        inscritos = []
        for s in self.estudiantes:
            # si curso en inscritos
            # usamos slicing/operaciones con listas para practicar
            if curso_id in s.cursos_inscritos:
                # buscar nota si existe
                nota = None
                for cid, n in s.notas:
                    if cid == curso_id:
                        nota = n
                        break
                inscritos.append((s.nombre, nota))
        if len(inscritos) == 0:
            print("No hay inscritos.")
        else:
            for nombre, nota in inscritos:
                print(f"{nombre} -> Nota: {nota}")

    def mejores_estudiantes(self, n=3):
        # ordena por promedio descendente y devuelve n mejores (sin usar sorted por insistencia del profe? usamos burbuja pequeña)
        # hacemos copia de (promedio, student)
        lista = []
        for s in self.estudiantes:
            lista.append([s.promedio(), s])
        # ordenamiento simple (bubble-like) para practicar bucles
        i = 0
        while i < len(lista) - 1:
            j = 0
            while j < len(lista) - 1 - i:
                if lista[j][0] < lista[j+1][0]:
                    # swap
                    tmp = lista[j]
                    lista[j] = lista[j+1]
                    lista[j+1] = tmp
                j += 1
            i += 1
        # tomamos primeros n (manejo de slicing)
        top = lista[:n]
        result = []
        for prom, s in top:
            result.append((s.nombre, prom))
        return result

    # ---- utilidad similar al ejercicio de estatus ----
    def determinar_estatus(self, nota):
        if nota > 100 or nota < 0:
            return "Ojo, esta nota está fuera de la escala de calificación"
        elif nota >= APROBADO:
            return "Aprobado"
        elif nota >= APLAZADO_MIN and nota < APROBADO:
            return "Aplazado"
        else:
            return "Reprobado"

    # ---- demostraciones de operadores lógicos y bit a bit (ejemplo didáctico) ----
    def demo_bits(self, a, b):
        print(f"\nDemo bits entre {a} y {b}:")
        print("AND (&):", a & b)
        print("OR (|):", a | b)
        print("XOR (^):", a ^ b)
        print("NOT (~a):", ~a)
        # desplazamientos
        print(f"{a} << 1:", a << 1)
        print(f"{b} >> 1:", b >> 1)
        