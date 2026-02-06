from flask import Blueprint, request, jsonify
from services.estudiante_service import EstudianteService
from exceptions.estudiante_duplicado import EstudianteDuplicadoException

estudiante_bp = Blueprint('estudiantes', __name__, url_prefix='/api/estudiantes')
estudiante_service = EstudianteService()

@estudiante_bp.route('', methods=['POST'])
def registrar_estudiante():
    """Registrar un nuevo estudiante"""
    try:
        data = request.get_json()
        
        # Validar datos
        if not data or not data.get('nombre') or not data.get('correo'):
            return jsonify({
                'error': 'nombre y correo son requeridos'
            }), 400
        
        estudiante = estudiante_service.registrar_estudiante(
            nombre=data.get('nombre'),
            correo=data.get('correo')
        )
        
        return jsonify({
            'mensaje': 'Estudiante registrado correctamente',
            'estudiante': {
                'id': estudiante.id,
                'nombre': estudiante.nombre,
                'correo': estudiante.correo,
                'fecha_registro': estudiante.fecha_registro.isoformat()
            }
        }), 201
    
    except EstudianteDuplicadoException as e:
        return jsonify({'error': str(e)}), 409
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@estudiante_bp.route('', methods=['GET'])
def obtener_estudiantes():
    """Obtener todos los estudiantes"""
    try:
        estudiantes = estudiante_service.obtener_todos_estudiantes()
        return jsonify({
            'estudiantes': [
                {
                    'id': e.id,
                    'nombre': e.nombre,
                    'correo': e.correo,
                    'fecha_registro': e.fecha_registro.isoformat()
                }
                for e in estudiantes
            ]
        }), 200
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@estudiante_bp.route('/<int:estudiante_id>', methods=['GET'])
def obtener_estudiante(estudiante_id):
    """Obtener un estudiante específico"""
    try:
        estudiante = estudiante_service.obtener_estudiante(estudiante_id)
        return jsonify({
            'estudiante': {
                'id': estudiante.id,
                'nombre': estudiante.nombre,
                'correo': estudiante.correo,
                'fecha_registro': estudiante.fecha_registro.isoformat()
            }
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@estudiante_bp.route('/<int:estudiante_id>', methods=['PUT'])
def actualizar_estudiante(estudiante_id):
    """Actualizar un estudiante"""
    try:
        data = request.get_json()
        
        if not data or not data.get('nombre'):
            return jsonify({'error': 'nombre es requerido'}), 400
        
        estudiante = estudiante_service.actualizar_estudiante(
            estudiante_id,
            nombre=data.get('nombre')
        )
        
        return jsonify({
            'mensaje': 'Estudiante actualizado correctamente',
            'estudiante': {
                'id': estudiante.id,
                'nombre': estudiante.nombre,
                'correo': estudiante.correo
            }
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@estudiante_bp.route('/<int:estudiante_id>', methods=['DELETE'])
def eliminar_estudiante(estudiante_id):
    """Eliminar un estudiante"""
    try:
        estudiante_service.eliminar_estudiante(estudiante_id)
        return jsonify({
            'mensaje': 'Estudiante eliminado correctamente'
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500