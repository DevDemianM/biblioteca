from config.database import db
from datetime import datetime, timedelta

class Prestamo(db.Model):
    """
    Modelo de Préstamo con encapsulamiento y buenas prácticas.
    
    Attributes:
        id (int): Identificador único del préstamo
        libro_id (int): ID del libro prestado (FK)
        estudiante_id (int): ID del estudiante que presta (FK)
        fecha_prestamo (DateTime): Fecha en que se realizó el préstamo
        fecha_devolucion_esperada (DateTime): Fecha esperada de devolución
        fecha_devolucion_real (DateTime): Fecha real de devolución (nullable)
        activo (bool): Indica si el préstamo está activo (sin devolver)
        libro (relationship): Relación con el objeto Libro
        estudiante (relationship): Relación con el objeto Estudiante
    
    Notes:
        - Por defecto, los préstamos tienen una duración de 14 días
        - Un préstamo se marca como inactivo cuando se devuelve
        - La propiedad 'vencido' verifica si pasó la fecha esperada
    
    Raises:
        ValueError: Si las fechas no son válidas o el estado es incorrecto
    """
    __tablename__ = 'prestamos'
    
    id = db.Column(db.Integer, primary_key=True)
    libro_id = db.Column(db.Integer, db.ForeignKey('libros.id'), nullable=False)
    estudiante_id = db.Column(db.Integer, db.ForeignKey('estudiantes.id'), nullable=False)
    _fecha_prestamo = db.Column('fecha_prestamo', db.DateTime, default=datetime.utcnow)
    _fecha_devolucion_esperada = db.Column('fecha_devolucion_esperada', db.DateTime)
    _fecha_devolucion_real = db.Column('fecha_devolucion_real', db.DateTime, nullable=True)
    _activo = db.Column('activo', db.Boolean, default=True)
    
    def __init__(self, libro_id, estudiante_id, dias_prestamo=14):
        """
        Inicializar un nuevo préstamo.
        
        Args:
            libro_id (int): ID del libro a prestar
            estudiante_id (int): ID del estudiante
            dias_prestamo (int): Duración del préstamo en días (default: 14)
        """
        self.libro_id = libro_id
        self.estudiante_id = estudiante_id
        self._fecha_prestamo = datetime.utcnow()
        self._fecha_devolucion_esperada = self._fecha_prestamo + timedelta(days=dias_prestamo)
        self._activo = True
    
    # ============ PROPIEDADES CON ENCAPSULAMIENTO ============
    
    @property
    def fecha_prestamo(self):
        """Obtener la fecha en que se realizó el préstamo"""
        return self._fecha_prestamo
    
    @property
    def fecha_devolucion_esperada(self):
        """Obtener la fecha esperada de devolución"""
        return self._fecha_devolucion_esperada
    
    @property
    def fecha_devolucion_real(self):
        """Obtener la fecha real de devolución (None si aún no se devolvió)"""
        return self._fecha_devolucion_real
    
    @fecha_devolucion_real.setter
    def fecha_devolucion_real(self, value):
        """
        Establecer la fecha real de devolución con validación.
        
        Args:
            value (DateTime): Fecha de devolución
            
        Raises:
            ValueError: Si la fecha es anterior a la del préstamo
        """
        if value and value < self._fecha_prestamo:
            raise ValueError("La fecha de devolución no puede ser anterior a la del préstamo")
        self._fecha_devolucion_real = value
    
    @property
    def activo(self):
        """Obtener si el préstamo está activo (no devuelto)"""
        return self._activo
    
    @activo.setter
    def activo(self, value):
        """
        Establecer el estado del préstamo.
        
        Args:
            value (bool): True si activo, False si devuelto
            
        Raises:
            ValueError: Si el valor no es booleano
        """
        if not isinstance(value, bool):
            raise ValueError("activo debe ser un booleano (True o False)")
        self._activo = value
    
    @property
    def vencido(self):
        """
        Verificar si el préstamo está vencido.
        
        Returns:
            bool: True si el préstamo activo está vencido, False en caso contrario
        """
        if not self._activo:
            return False
        return datetime.utcnow() > self._fecha_devolucion_esperada
    
    @property
    def dias_restantes(self):
        """
        Calcular días restantes para devolver el libro.
        
        Returns:
            int: Número de días restantes (negativo si está vencido)
        """
        if not self._activo:
            return 0
        diferencia = self._fecha_devolucion_esperada - datetime.utcnow()
        return diferencia.days
    
    # ============ MÉTODOS ÚTILES ============
    
    def marcar_como_devuelto(self):
        """
        Marcar el préstamo como devuelto.
        
        Establece la fecha real de devolución a ahora y marca como inactivo.
        """
        self._fecha_devolucion_real = datetime.utcnow()
        self._activo = False
    
    def calcular_multa(self, valor_por_dia=5):
        """
        Calcular multa por retraso en la devolución.
        
        Args:
            valor_por_dia (float): Valor de la multa por día de retraso (default: 5)
        
        Returns:
            float: Monto de la multa (0 si no está vencido)
        """
        if not self.vencido:
            return 0
        dias_retraso = abs(self.dias_restantes)
        return dias_retraso * valor_por_dia
    
    def to_dict(self):
        """
        Convertir el objeto Préstamo a diccionario.
        
        Returns:
            dict: Representación en diccionario del préstamo
        """
        return {
            'id': self.id,
            'libro_id': self.libro_id,
            'estudiante_id': self.estudiante_id,
            'fecha_prestamo': self.fecha_prestamo.isoformat() if self.fecha_prestamo else None,
            'fecha_devolucion_esperada': self.fecha_devolucion_esperada.isoformat() if self.fecha_devolucion_esperada else None,
            'fecha_devolucion_real': self.fecha_devolucion_real.isoformat() if self.fecha_devolucion_real else None,
            'activo': self.activo,
            'vencido': self.vencido,
            'dias_restantes': self.dias_restantes,
            'multa_estimada': self.calcular_multa()
        }
    
    def __repr__(self):
        """Representación en string del objeto"""
        estado = "✓ Activo" if self._activo else "✗ Devuelto"
        vencido = " [VENCIDO]" if self.vencido else ""
        return f"<Préstamo id={self.id} libro={self.libro_id} estudiante={self.estudiante_id} {estado}{vencido}>"
