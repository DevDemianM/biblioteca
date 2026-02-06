class LibroNoDisponibleException(Exception):
    """
    Excepción lanzada cuando se intenta prestar un libro que no está disponible.
    
    Esta excepción representa un error de validación de negocio donde el sistema
    intenta prestar un libro que ya está siendo prestado a otro estudiante.
    
    Attributes:
        message (str): Mensaje descriptivo del error
    
    HTTP Status: 409 Conflict
    
    Example:
        >>> raise LibroNoDisponibleException(
        ...     f"El libro '{titulo}' no está disponible"
        ... )
    """
    pass