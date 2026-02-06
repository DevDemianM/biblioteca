from config.database import db

class Libro(db.Model):
    """
    Modelo de Libro con encapsulamiento y buenas prácticas.
    
    Attributes:
        id (int): Identificador único del libro
        titulo (str): Título del libro (3-200 caracteres)
        autor (str): Autor del libro (3-100 caracteres)
        isbn (str): ISBN único del libro
        disponible (bool): Indica si el libro está disponible para prestar
        prestamos (relationship): Relación con préstamos registrados
    
    Raises:
        ValueError: Si los datos no cumplen con las restricciones
        IntegrityError: Si el ISBN es duplicado
    """
    __tablename__ = 'libros'
    
    id = db.Column(db.Integer, primary_key=True)
    _titulo = db.Column('titulo', db.String(200), nullable=False)
    _autor = db.Column('autor', db.String(100), nullable=False)
    _isbn = db.Column('isbn', db.String(20), unique=True, nullable=False)
    _disponible = db.Column('disponible', db.Boolean, default=True)
    
    # Relación con préstamos (un libro puede tener muchos préstamos)
    prestamos = db.relationship('Prestamo', backref='libro', lazy=True, cascade='all, delete-orphan')
    
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo  # Usa setters para validación
        self.autor = autor
        self._isbn = isbn
        self._disponible = True
    
    # ============ PROPIEDADES CON ENCAPSULAMIENTO ============
    
    @property
    def titulo(self):
        """Obtener el título del libro"""
        return self._titulo
    
    @titulo.setter
    def titulo(self, value):
        """
        Establecer el título del libro con validación.
        
        Args:
            value (str): Título a asignar
            
        Raises:
            ValueError: Si el título está vacío o tiene menos de 3 caracteres
        """
        if not value or len(value.strip()) < 3:
            raise ValueError("El título debe tener al menos 3 caracteres")
        self._titulo = value.strip()
    
    @property
    def autor(self):
        """Obtener el autor del libro"""
        return self._autor
    
    @autor.setter
    def autor(self, value):
        """
        Establecer el autor del libro con validación.
        
        Args:
            value (str): Autor a asignar
            
        Raises:
            ValueError: Si el autor está vacío o tiene menos de 3 caracteres
        """
        if not value or len(value.strip()) < 3:
            raise ValueError("El autor debe tener al menos 3 caracteres")
        self._autor = value.strip()
    
    @property
    def isbn(self):
        """Obtener el ISBN del libro (propiedad de solo lectura)"""
        return self._isbn
    
    @property
    def disponible(self):
        """Obtener el estado de disponibilidad del libro"""
        return self._disponible
    
    @disponible.setter
    def disponible(self, value):
        """
        Establecer el estado de disponibilidad.
        
        Args:
            value (bool): True si está disponible, False si no
            
        Raises:
            ValueError: Si el valor no es booleano
        """
        if not isinstance(value, bool):
            raise ValueError("disponible debe ser un booleano (True o False)")
        self._disponible = value
    
    # ============ MÉTODOS ÚTILES ============
    
    def marcar_como_prestado(self):
        """Marcar el libro como prestado (no disponible)"""
        self.disponible = False
    
    def marcar_como_disponible(self):
        """Marcar el libro como disponible (devuelto)"""
        self.disponible = True
    
    def obtener_prestamos_activos(self):
        """
        Obtener la cantidad de préstamos activos del libro.
        
        Returns:
            int: Cantidad de préstamos activos
        """
        return sum(1 for prestamo in self.prestamos if prestamo.activo)
    
    def to_dict(self):
        """
        Convertir el objeto Libro a diccionario.
        
        Returns:
            dict: Representación en diccionario del libro
        """
        return {
            'id': self.id,
            'titulo': self.titulo,
            'autor': self.autor,
            'isbn': self.isbn,
            'disponible': self.disponible,
            'prestamos_activos': self.obtener_prestamos_activos()
        }
    
    def __repr__(self):
        """Representación en string del objeto"""
        estado = "✓ Disponible" if self._disponible else "✗ Prestado"
        return f"<Libro id={self.id} '{self._titulo}' - {self._autor} [{estado}]>"
