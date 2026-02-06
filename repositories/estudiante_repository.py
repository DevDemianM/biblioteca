from models.estudiante import Estudiante
from config.database import db

class EstudianteRepository:
    """Repository para manejar operaciones de Estudiante"""
    
    @staticmethod
    def crear(nombre, correo):
        """Crear un nuevo estudiante"""
        estudiante = Estudiante(nombre=nombre, correo=correo)
        db.session.add(estudiante)
        db.session.commit()
        return estudiante
    
    @staticmethod
    def obtener_por_id(estudiante_id):
        """Obtener estudiante por ID"""
        return Estudiante.query.get(estudiante_id)
    
    @staticmethod
    def obtener_por_correo(correo):
        """Obtener estudiante por correo"""
        return Estudiante.query.filter_by(_correo=correo).first()
    
    @staticmethod
    def obtener_todos():
        """Obtener todos los estudiantes"""
        return Estudiante.query.all()
    
    @staticmethod
    def actualizar(estudiante_id, nombre=None):
        """Actualizar datos de un estudiante"""
        estudiante = Estudiante.query.get(estudiante_id)
        if estudiante and nombre:
            estudiante.nombre = nombre
            db.session.commit()
        return estudiante
    
    @staticmethod
    def eliminar(estudiante_id):
        """Eliminar un estudiante"""
        estudiante = Estudiante.query.get(estudiante_id)
        if estudiante:
            db.session.delete(estudiante)
            db.session.commit()
        return estudiante