# EST/__init__.py
"""
Paquete EST - Estudiantes Prácticas
Exporta las clases principales para uso desde fuera del paquete.
"""
from .student import Student
from .course import Course
from .university import University

__all__ = ["Student", "Course", "University"]
