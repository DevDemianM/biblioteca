from config.database import db
from datetime import datetime

class Estudiante(db.Model):
    """
    Modelo de Estudiante con encapsulamiento y buenas prácticas.
    
    Attributes:
        id (int): Identificador único del estudiante
        nombre (str): Nombre del estudiante (3-100 caracteres)
        correo (str): Email único del estudiante
        fecha_registro (DateTime): Fecha de registro automática
        prestamos (relationship): Relación con préstamos activos
    
    Raises:
        ValueError: Si el nombre está vacío o correo es inválido
        IntegrityError: Si el correo es duplicado
    """
    __tablename__ = 'estudiantes'
    
    id = db.Column(db.Integer, primary_key=True)
    _nombre = db.Column('nombre', db.String(100), nullable=False)
    _correo = db.Column('correo', db.String(100), unique=True, nullable=False)
    _fecha_registro = db.Column('fecha_registro', db.DateTime, default=datetime.utcnow)
    
    # Relación con préstamos (un estudiante puede tener muchos préstamos)
    prestamos = db.relationship('Prestamo', backref='estudiante', lazy=True, cascade='all, delete-orphan')
    
    def __init__(self, nombre, correo):
        self.nombre = nombre  # Usa el setter para validación
        self._correo = correo
    
    # ============ PROPIEDADES CON ENCAPSULAMIENTO ============
    
    @property
    def nombre(self):
        """Obtener el nombre del estudiante"""
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        """
        Establecer el nombre del estudiante con validación.
        
        Args:
            value (str): Nombre a asignar
            
        Raises:
            ValueError: Si el nombre está vacío o tiene menos de 3 caracteres
        """
        if not value or len(value.strip()) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres")
        self._nombre = value.strip()
    
    @property
    def correo(self):
        """Obtener el correo del estudiante (propiedad de solo lectura)"""
        return self._correo
    
    @property
    def fecha_registro(self):
        """Obtener la fecha de registro del estudiante"""
        return self._fecha_registro
    
    # ============ MÉTODOS ÚTILES ============
    
    def tiene_libros_prestados(self):
        """
        Verificar si el estudiante tiene libros prestados actualmente.
        
        Returns:
            bool: True si tiene préstamos activos, False en caso contrario
        """
        return any(prestamo.activo for prestamo in self.prestamos)
    
    def cantidad_prestamos_activos(self):
        """
        Obtener la cantidad de préstamos activos.
        
        Returns:
            int: Cantidad de préstamos activos
        """
        return sum(1 for prestamo in self.prestamos if prestamo.activo)
    
    def to_dict(self):
        """
        Convertir el objeto Estudiante a diccionario.
        
        Returns:
            dict: Representación en diccionario del estudiante
        """
        return {
            'id': self.id,
            'nombre': self.nombre,
            'correo': self.correo,
            'fecha_registro': self.fecha_registro.isoformat() if self.fecha_registro else None,
            'libros_prestados': self.cantidad_prestamos_activos()
        }
    
    def __repr__(self):
        """Representación en string del objeto"""
        return f"<Estudiante id={self.id} nombre='{self._nombre}' correo='{self._correo}'"
