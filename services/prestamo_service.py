from repositories.prestamo_repository import PrestamoRepository
from repositories.libro_repository import LibroRepository
from repositories.estudiante_repository import EstudianteRepository
from exceptions.libro_no_disponible import LibroNoDisponibleException
from exceptions.prestamo_no_encontrado import PrestamoNoEncontradoException
from config.database import db

class PrestamoService:
    """Servicio de negocio para Préstamos"""
    
    def __init__(self, prestamo_repo=None, libro_repo=None, estudiante_repo=None):
        self.prestamo_repo = prestamo_repo or PrestamoRepository()
        self.libro_repo = libro_repo or LibroRepository()
        self.estudiante_repo = estudiante_repo or EstudianteRepository()
    
    def prestar_libro(self, libro_id, estudiante_id):
        """
        Prestar un libro a un estudiante
        
        Args:
            libro_id: ID del libro a prestar
            estudiante_id: ID del estudiante que presta
            
        Returns:
            Objeto Préstamo creado
            
        Raises:
            ValueError: Si el libro o estudiante no existe
            LibroNoDisponibleException: Si el libro no está disponible
        """
        # Validar que el libro existe
        libro = self.libro_repo.obtener_por_id(libro_id)
        if not libro:
            raise ValueError(f"El libro con ID {libro_id} no existe")
        
        # Validar que el libro está disponible
        if not libro.disponible:
            raise LibroNoDisponibleException(
                f"El libro '{libro.titulo}' no está disponible para prestar"
            )
        
        # Validar que el estudiante existe
        estudiante = self.estudiante_repo.obtener_por_id(estudiante_id)
        if not estudiante:
            raise ValueError(f"El estudiante con ID {estudiante_id} no existe")
        
        # Crear el préstamo
        prestamo = self.prestamo_repo.crear(libro_id, estudiante_id)
        
        # Marcar el libro como no disponible
        libro.disponible = False
        db.session.commit()
        
        return prestamo
    
    def devolver_libro(self, libro_id):
        """
        Devolver un libro prestado
        
        Args:
            libro_id: ID del libro a devolver
            
        Returns:
            Objeto Préstamo actualizado
            
        Raises:
            ValueError: Si el libro no existe
            PrestamoNoEncontradoException: Si no hay préstamo activo
        """
        # Validar que el libro existe
        libro = self.libro_repo.obtener_por_id(libro_id)
        if not libro:
            raise ValueError(f"El libro con ID {libro_id} no existe")
        
        # Obtener el préstamo activo
        prestamo = self.prestamo_repo.obtener_prestamo_activo(libro_id)
        if not prestamo:
            raise PrestamoNoEncontradoException(
                f"No hay un préstamo activo para el libro '{libro.titulo}'"
            )
        
        # Actualizar el préstamo
        prestamo_actualizado = self.prestamo_repo.actualizar_devolucion(prestamo.id)
        
        # Marcar el libro como disponible
        libro.disponible = True
        db.session.commit()
        
        return prestamo_actualizado
    
    def obtener_prestamos_estudiante(self, estudiante_id):
        """Obtener todos los préstamos activos de un estudiante"""
        estudiante = self.estudiante_repo.obtener_por_id(estudiante_id)
        if not estudiante:
            raise ValueError(f"El estudiante con ID {estudiante_id} no existe")
        
        return self.prestamo_repo.obtener_prestamos_activos_estudiante(estudiante_id)
    
    def obtener_prestamo(self, prestamo_id):
        """Obtener un préstamo específico"""
        prestamo = self.prestamo_repo.obtener_por_id(prestamo_id)
        if not prestamo:
            raise ValueError(f"El préstamo con ID {prestamo_id} no existe")
        return prestamo
    
    def obtener_todos_prestamos(self):
        """Obtener todos los préstamos"""
        return self.prestamo_repo.obtener_todos()
