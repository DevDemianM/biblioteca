from flask import Blueprint, request, jsonify
from services.prestamo_service import PrestamoService
from exceptions.libro_no_disponible import LibroNoDisponibleException
from exceptions.prestamo_no_encontrado import PrestamoNoEncontradoException

prestamo_bp = Blueprint('prestamos', __name__, url_prefix='/api/prestamos')
prestamo_service = PrestamoService()

@prestamo_bp.route('', methods=['POST'])
def prestar_libro():
    """Prestar un libro a un estudiante"""
    try:
        data = request.get_json()
        
        if not data or not data.get('libro_id') or not data.get('estudiante_id'):
            return jsonify({
                'error': 'libro_id y estudiante_id son requeridos'
            }), 400
        
        prestamo = prestamo_service.prestar_libro(
            libro_id=data.get('libro_id'),
            estudiante_id=data.get('estudiante_id')
        )
        
        return jsonify({
            'mensaje': 'Libro prestado correctamente',
            'prestamo': {
                'id': prestamo.id,
                'libro_id': prestamo.libro_id,
                'estudiante_id': prestamo.estudiante_id,
                'fecha_prestamo': prestamo.fecha_prestamo.isoformat(),
                'fecha_devolucion_esperada': prestamo.fecha_devolucion_esperada.isoformat(),
                'activo': prestamo.activo
            }
        }), 201
    
    except LibroNoDisponibleException as e:
        return jsonify({'error': str(e)}), 409
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@prestamo_bp.route('/devolver', methods=['POST'])
def devolver_libro():
    """Devolver un libro prestado"""
    try:
        data = request.get_json()
        
        if not data or not data.get('libro_id'):
            return jsonify({'error': 'libro_id es requerido'}), 400
        
        prestamo = prestamo_service.devolver_libro(libro_id=data.get('libro_id'))
        
        return jsonify({
            'mensaje': 'Libro devuelto correctamente',
            'prestamo': {
                'id': prestamo.id,
                'libro_id': prestamo.libro_id,
                'estudiante_id': prestamo.estudiante_id,
                'fecha_prestamo': prestamo.fecha_prestamo.isoformat(),
                'fecha_devolucion_esperada': prestamo.fecha_devolucion_esperada.isoformat(),
                'fecha_devolucion_real': prestamo.fecha_devolucion_real.isoformat() if prestamo.fecha_devolucion_real else None,
                'activo': prestamo.activo
            }
        }), 200
    
    except PrestamoNoEncontradoException as e:
        return jsonify({'error': str(e)}), 404
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@prestamo_bp.route('', methods=['GET'])
def obtener_prestamos():
    """Obtener todos los préstamos"""
    try:
        prestamos = prestamo_service.obtener_todos_prestamos()
        return jsonify({
            'prestamos': [
                {
                    'id': p.id,
                    'libro_id': p.libro_id,
                    'estudiante_id': p.estudiante_id,
                    'fecha_prestamo': p.fecha_prestamo.isoformat(),
                    'fecha_devolucion_esperada': p.fecha_devolucion_esperada.isoformat(),
                    'fecha_devolucion_real': p.fecha_devolucion_real.isoformat() if p.fecha_devolucion_real else None,
                    'activo': p.activo,
                    'vencido': p.vencido
                }
                for p in prestamos
            ]
        }), 200
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@prestamo_bp.route('/<int:prestamo_id>', methods=['GET'])
def obtener_prestamo(prestamo_id):
    """Obtener un préstamo específico"""
    try:
        prestamo = prestamo_service.obtener_prestamo(prestamo_id)
        return jsonify({
            'prestamo': {
                'id': prestamo.id,
                'libro_id': prestamo.libro_id,
                'estudiante_id': prestamo.estudiante_id,
                'fecha_prestamo': prestamo.fecha_prestamo.isoformat(),
                'fecha_devolucion_esperada': prestamo.fecha_devolucion_esperada.isoformat(),
                'fecha_devolucion_real': prestamo.fecha_devolucion_real.isoformat() if prestamo.fecha_devolucion_real else None,
                'activo': prestamo.activo,
                'vencido': prestamo.vencido
            }
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500

@prestamo_bp.route('/estudiante/<int:estudiante_id>', methods=['GET'])
def obtener_prestamos_estudiante(estudiante_id):
    """Obtener préstamos activos de un estudiante"""
    try:
        prestamos = prestamo_service.obtener_prestamos_estudiante(estudiante_id)
        return jsonify({
            'prestamos': [
                {
                    'id': p.id,
                    'libro_id': p.libro_id,
                    'fecha_prestamo': p.fecha_prestamo.isoformat(),
                    'fecha_devolucion_esperada': p.fecha_devolucion_esperada.isoformat(),
                    'vencido': p.vencido
                }
                for p in prestamos
            ]
        }), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': f'Error interno: {str(e)}'}), 500
