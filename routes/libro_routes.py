from flask import Blueprint, request, jsonify
from services.libro_service import LibroService

libro_bp = Blueprint('libros', __name__, url_prefix='/api/libros')
libro_service = LibroService()

@libro_bp.route('', methods=['POST'])
def registrar_libro():
    """Registrar un nuevo libro"""
    try:
        data = request.get_json()
        
        if not data or not data.get('titulo') or not data.get('autor') or not data.get('isbn'):
            return jsonify({
                'error': 'titulo, autor e isbn son requeridos'
            }), 400
        
        libro = libro_service.registrar_libro(
            titulo=data.get('titulo'),
            autor=data.get('autor'),
            isbn=data.get('isbn')
        )
        
        return jsonify({
            'mensaje': 'Libro registrado correctamente',
            'libro': {
                'id': libro.id,
                'titulo': libro.titulo,
                'autor': libro.autor,
                'isbn': libro.isbn,
                'disponible': libro.disponible
            }
        }), 201
    
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@libro_bp.route('', methods=['GET'])
def obtener_libros():
    """Obtener todos los libros"""
    try:
        libros = libro_service.obtener_todos_libros()
        return jsonify({
            'libros': [
                {
                    'id': l.id,
                    'titulo': l.titulo,
                    'autor': l.autor,
                    'isbn': l.isbn,
                    'disponible': l.disponible
                }
                for l in libros
            ]
        }), 200
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@libro_bp.route('/disponibles', methods=['GET'])
def obtener_libros_disponibles():
    """Obtener libros disponibles"""
    try:
        libros = libro_service.obtener_libros_disponibles()
        return jsonify({
            'libros': [
                {
                    'id': l.id,
                    'titulo': l.titulo,
                    'autor': l.autor,
                    'isbn': l.isbn,
                    'disponible': l.disponible
                }
                for l in libros
            ]
        }), 200
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@libro_bp.route('/<int:libro_id>', methods=['GET'])
def obtener_libro(libro_id):
    """Obtener un libro específico"""
    try:
        libro = libro_service.obtener_libro(libro_id)
        return jsonify({
            'libro': {
                'id': libro.id,
                'titulo': libro.titulo,
                'autor': libro.autor,
                'isbn': libro.isbn,
                'disponible': libro.disponible
            }
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@libro_bp.route('/<int:libro_id>', methods=['PUT'])
def actualizar_libro(libro_id):
    """Actualizar un libro"""
    try:
        data = request.get_json()
        
        libro = libro_service.actualizar_libro(
            libro_id,
            titulo=data.get('titulo'),
            autor=data.get('autor')
        )
        
        return jsonify({
            'mensaje': 'Libro actualizado correctamente',
            'libro': {
                'id': libro.id,
                'titulo': libro.titulo,
                'autor': libro.autor,
                'isbn': libro.isbn
            }
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@libro_bp.route('/<int:libro_id>', methods=['DELETE'])
def eliminar_libro(libro_id):
    """Eliminar un libro"""
    try:
        libro_service.eliminar_libro(libro_id)
        return jsonify({
            'mensaje': 'Libro eliminado correctamente'
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500