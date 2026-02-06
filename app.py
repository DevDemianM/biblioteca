from flask import Flask, render_template, jsonify
from flask_cors import CORS
from config.database import init_db
from routes import estudiante_bp, libro_bp, prestamo_bp

def create_app():
    """Factory para crear la aplicación Flask"""
    app = Flask(__name__, 
                static_folder='static',
                static_url_path='/static',
                template_folder='templates')
    
    # Habilitar CORS
    CORS(app)
    
    # Configuración
    app.config['JSON_SORT_KEYS'] = False
    
    # Inicializar base de datos
    init_db(app)
    
    # Registrar blueprints (API)
    app.register_blueprint(estudiante_bp)
    app.register_blueprint(libro_bp)
    app.register_blueprint(prestamo_bp)
    
    # Ruta de bienvenida - Servir el HTML principal
    @app.route('/')
    def index():
        return render_template('index.html')
    
    # Ruta de API info
    @app.route('/api', methods=['GET'])
    def api_info():
        return jsonify({
            'nombre': 'API Biblioteca',
            'version': '1.0.0',
            'descripcion': 'Sistema de gestión de biblioteca con SOLID',
            'endpoints': {
                'estudiantes': '/api/estudiantes',
                'libros': '/api/libros',
                'prestamos': '/api/prestamos'
            }
        }), 200
    
    # Manejo de errores global
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Recurso no encontrado'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Error interno del servidor'}), 500
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
