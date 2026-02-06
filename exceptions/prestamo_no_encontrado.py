class PrestamoNoEncontradoException(Exception):
    """
    Excepción lanzada cuando se intenta devolver un libro sin un préstamo activo.
    
    Esta excepción representa un error de validación de negocio donde el sistema
    intenta devolver un libro que no tiene un préstamo activo registrado.
    
    Attributes:
        message (str): Mensaje descriptivo del error
    
    HTTP Status: 404 Not Found
    
    Example:
        >>> raise PrestamoNoEncontradoException(
        ...     f"No hay préstamo activo para el libro: {titulo}"
        ... )
    """
    pass