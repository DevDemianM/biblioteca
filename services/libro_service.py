from repositories.libro_repository import LibroRepository

class LibroService:
    """Servicio de negocio para Libros"""
    
    def __init__(self, repository=None):
        self.repository = repository or LibroRepository()
    
    def registrar_libro(self, titulo, autor, isbn):
        """
        Registrar un nuevo libro en la biblioteca
        
        Args:
            titulo: Título del libro
            autor: Autor del libro
            isbn: ISBN único del libro
            
        Returns:
            Objeto Libro creado
            
        Raises:
            ValueError: Si los datos no son válidos
        """
        # Validar datos
        if not titulo or len(titulo.strip()) == 0:
            raise ValueError("El título del libro no puede estar vacío")
        
        if not autor or len(autor.strip()) == 0:
            raise ValueError("El autor del libro no puede estar vacío")
        
        if not isbn or len(isbn.strip()) == 0:
            raise ValueError("El ISBN no puede estar vacío")
        
        # Validar que el ISBN sea único
        libro_existente = self.repository.obtener_por_isbn(isbn)
        if libro_existente:
            raise ValueError(f"Ya existe un libro con el ISBN: {isbn}")
        
        return self.repository.crear(titulo, autor, isbn)
    
    def obtener_libro(self, libro_id):
        """Obtener un libro por ID"""
        libro = self.repository.obtener_por_id(libro_id)
        if not libro:
            raise ValueError(f"El libro con ID {libro_id} no existe")
        return libro
    
    def obtener_todos_libros(self):
        """Obtener todos los libros"""
        return self.repository.obtener_todos()
    
    def obtener_libros_disponibles(self):
        """Obtener libros disponibles para prestar"""
        return self.repository.obtener_disponibles()
    
    def actualizar_libro(self, libro_id, titulo=None, autor=None):
        """Actualizar información de un libro"""
        libro = self.obtener_libro(libro_id)
        return self.repository.actualizar(libro_id, titulo, autor)
    
    def eliminar_libro(self, libro_id):
        """Eliminar un libro"""
        libro = self.obtener_libro(libro_id)
        return self.repository.eliminar(libro_id)