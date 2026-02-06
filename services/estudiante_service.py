from repositories.estudiante_repository import EstudianteRepository
from exceptions.estudiante_duplicado import EstudianteDuplicadoException

class EstudianteService:
    """Servicio de negocio para Estudiantes"""
    
    def __init__(self, repository=None):
        self.repository = repository or EstudianteRepository()
    
    def registrar_estudiante(self, nombre, correo):
        """
        Registrar un nuevo estudiante
        
        Args:
            nombre: Nombre del estudiante
            correo: Correo electrónico único
            
        Returns:
            Objeto Estudiante creado
            
        Raises:
            EstudianteDuplicadoException: Si el correo ya existe
            ValueError: Si los datos no son válidos
        """
        # Validar que el correo no exista
        estudiante_existente = self.repository.obtener_por_correo(correo)
        if estudiante_existente:
            raise EstudianteDuplicadoException(
                f"Ya existe un estudiante registrado con el correo: {correo}"
            )
        
        # Validar datos
        if not nombre or len(nombre.strip()) == 0:
            raise ValueError("El nombre del estudiante no puede estar vacío")
        
        if not correo or '@' not in correo:
            raise ValueError("El correo debe ser válido")
        
        # Crear el estudiante
        return self.repository.crear(nombre, correo)
    
    def obtener_estudiante(self, estudiante_id):
        """Obtener un estudiante por ID"""
        estudiante = self.repository.obtener_por_id(estudiante_id)
        if not estudiante:
            raise ValueError(f"El estudiante con ID {estudiante_id} no existe")
        return estudiante
    
    def obtener_todos_estudiantes(self):
        """Obtener lista de todos los estudiantes"""
        return self.repository.obtener_todos()
    
    def actualizar_estudiante(self, estudiante_id, nombre):
        """Actualizar nombre de un estudiante"""
        estudiante = self.obtener_estudiante(estudiante_id)
        if not nombre or len(nombre.strip()) == 0:
            raise ValueError("El nombre no puede estar vacío")
        return self.repository.actualizar(estudiante_id, nombre)
    
    def eliminar_estudiante(self, estudiante_id):
        """Eliminar un estudiante"""
        estudiante = self.obtener_estudiante(estudiante_id)
        return self.repository.eliminar(estudiante_id)