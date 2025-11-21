# EST/student.py

class Student:
    """
    Representa un estudiante con id, nombre y notas por curso.
    notas es una lista de tuplas: (curso_id, nota)
    """
    def __init__(self, id_estudiante, nombre):
        self.id_estudiante = id_estudiante
        self.nombre = nombre
        self.notas = []  # lista de (curso_id, nota)
        self.cursos_inscritos = []  # lista de ids de curso

    def inscribir(self, curso_id):
        if curso_id not in self.cursos_inscritos:
            self.cursos_inscritos.append(curso_id)

    def asignar_nota(self, curso_id, nota):
        # Reemplaza nota si ya existe para ese curso
        i = 0
        while i < len(self.notas):
            if self.notas[i][0] == curso_id:
                # sustituimos la tupla
                self.notas[i] = (curso_id, nota)
                return
            i += 1
        # si no existía, agregamos
        self.notas.append((curso_id, nota))

    def promedio(self):
        # si no tiene notas -> 0.0
        if len(self.notas) == 0:
            return 0.0
        total = 0.0
        for _, n in self.notas:
            total += n
        return total / len(self.notas)

    def __str__(self):
        return f"{self.nombre} (ID:{self.id_estudiante})"

    # utilidad vista en clase: invertir número (ejemplo práctico)
    def invertir_id(self):
        numero = abs(self.id_estudiante)  # solo enteros
        reverso = 0
        while numero > 0:
            digito = numero % 10
            reverso = reverso * 10 + digito
            numero = numero // 10
        return reverso
    