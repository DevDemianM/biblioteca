class EstudianteDuplicadoException(Exception):
    """
    Excepción lanzada cuando se intenta registrar un estudiante con un correo que ya existe.
    
    Esta excepción representa un error de validación de negocio donde el sistema
    intenta crear un estudiante pero el correo electrónico ya está registrado.
    
    Attributes:
        message (str): Mensaje descriptivo del error
    
    HTTP Status: 409 Conflict
    
    Example:
        >>> raise EstudianteDuplicadoException(
        ...     f"Ya existe estudiante con correo: {correo}"
        ... )
    """
    pass