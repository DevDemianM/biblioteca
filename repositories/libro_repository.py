from models.libro import Libro
from config.database import db

class LibroRepository:
    """Repository para manejar operaciones de Libro"""
    
    @staticmethod
    def crear(titulo, autor, isbn):
        """Crear un nuevo libro"""
        libro = Libro(titulo=titulo, autor=autor, isbn=isbn)
        db.session.add(libro)
        db.session.commit()
        return libro
    
    @staticmethod
    def obtener_por_id(libro_id):
        """Obtener libro por ID"""
        return Libro.query.get(libro_id)
    
    @staticmethod
    def obtener_por_isbn(isbn):
        """Obtener libro por ISBN"""
        return Libro.query.filter_by(_isbn=isbn).first()
    
    @staticmethod
    def obtener_todos():
        """Obtener todos los libros"""
        return Libro.query.all()
    
    @staticmethod
    def obtener_disponibles():
        """Obtener libros disponibles"""
        return Libro.query.filter_by(_disponible=True).all()
    
    @staticmethod
    def actualizar(libro_id, titulo=None, autor=None):
        """Actualizar datos de un libro"""
        libro = Libro.query.get(libro_id)
        if libro:
            if titulo:
                libro.titulo = titulo
            if autor:
                libro.autor = autor
            db.session.commit()
        return libro
    
    @staticmethod
    def eliminar(libro_id):
        """Eliminar un libro"""
        libro = Libro.query.get(libro_id)
        if libro:
            db.session.delete(libro)
            db.session.commit()
        return libro