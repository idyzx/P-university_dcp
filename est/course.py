# EST/course.py

class Course:
    """
    Curso con identificador, nombre y créditos.
    """
    def __init__(self, curso_id, nombre, creditos):
        self.curso_id = curso_id
        self.nombre = nombre
        self.creditos = creditos

    def __str__(self):
        return f"{self.nombre} (ID:{self.curso_id}, créditos:{self.creditos})"
    