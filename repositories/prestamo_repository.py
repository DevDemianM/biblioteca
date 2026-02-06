from models.prestamo import Prestamo
from config.database import db
from datetime import datetime

class PrestamoRepository:
    """Repository para manejar operaciones de Préstamo"""
    
    @staticmethod
    def crear(libro_id, estudiante_id, dias_prestamo=14):
        """Crear un nuevo préstamo"""
        prestamo = Prestamo(
            libro_id=libro_id,
            estudiante_id=estudiante_id,
            dias_prestamo=dias_prestamo
        )
        db.session.add(prestamo)
        db.session.commit()
        return prestamo
    
    @staticmethod
    def obtener_por_id(prestamo_id):
        """Obtener préstamo por ID"""
        return Prestamo.query.get(prestamo_id)
    
    @staticmethod
    def obtener_prestamo_activo(libro_id):
        """Obtener el préstamo activo de un libro"""
        return Prestamo.query.filter_by(
            libro_id=libro_id,
            _activo=True
        ).first()
    
    @staticmethod
    def obtener_prestamos_activos_estudiante(estudiante_id):
        """Obtener todos los préstamos activos de un estudiante"""
        return Prestamo.query.filter_by(
            estudiante_id=estudiante_id,
            _activo=True
        ).all()
    
    @staticmethod
    def obtener_todos():
        """Obtener todos los préstamos"""
        return Prestamo.query.all()
    
    @staticmethod
    def actualizar_devolucion(prestamo_id):
        """Actualizar un préstamo como devuelto"""
        prestamo = Prestamo.query.get(prestamo_id)
        if prestamo:
            prestamo.fecha_devolucion_real = datetime.utcnow()
            prestamo.activo = False
            db.session.commit()
        return prestamo
    
    @staticmethod
    def eliminar(prestamo_id):
        """Eliminar un préstamo"""
        prestamo = Prestamo.query.get(prestamo_id)
        if prestamo:
            db.session.delete(prestamo)
            db.session.commit()
        return prestamo
