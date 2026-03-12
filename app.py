from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Configuración de la base de datos SQLite (se creará el archivo estudiantes.db en la misma carpeta)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'estudiantes.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicialización de SQLAlchemy para manejar la base de datos
db = SQLAlchemy(app)

# Definición del modelo (Representa la tabla 'estudiante' en la base de datos)
class Estudiante(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    carrera = db.Column(db.String(100), nullable=False)
    semestre = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        """Método auxiliar para convertir el objeto a un diccionario (útil para devolver JSON)."""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'carrera': self.carrera,
            'semestre': self.semestre
        }

# ==========================================
# ENDPOINTS (Rutas de la API)
# ==========================================

# Endpoint de bienvenida (ruta principal "/")
@app.route('/', methods=['GET'])
def inicio():
    return jsonify({
        'mensaje': 'Bienvenido a la API de Estudiantes',
        'instrucciones': 'Accede a http://127.0.0.1:5000/estudiantes para consultar o registrar estudiantes.'
    }), 200

# 1. Endpoint POST para agregar registros
@app.route('/estudiantes', methods=['POST'])
def agregar_estudiante():
    datos = request.get_json()

    # Validar que el cliente envió todos los datos necesarios
    if not datos or 'nombre' not in datos or 'carrera' not in datos or 'semestre' not in datos:
        return jsonify({'error': 'Faltan datos. Se requiere nombre, carrera y semestre.'}), 400

    # Crear un nuevo objeto Estudiante con los datos recibidos
    nuevo_estudiante = Estudiante(
        nombre=datos['nombre'],
        carrera=datos['carrera'],
        semestre=datos['semestre']
    )
    
    # Agregar a la sesión de la base de datos y confirmar (guardar)
    db.session.add(nuevo_estudiante)
    db.session.commit()

    return jsonify({
        'mensaje': 'Estudiante registrado con éxito',
        'estudiante': nuevo_estudiante.to_dict()
    }), 201


# 2. Endpoint GET para consultar todos los estudiantes almacenados
@app.route('/estudiantes', methods=['GET'])
def obtener_estudiantes():
    # Realizar consulta a la base de datos para obtener todos los registros
    estudiantes = Estudiante.query.all()
    
    # Convertir la lista de objetos a una lista de diccionarios
    resultado = [estudiante.to_dict() for estudiante in estudiantes]
    
    return jsonify(resultado), 200

if __name__ == '__main__':
    # Crear el archivo de la base de datos y la tabla si aún no existen
    with app.app_context():
        db.create_all()
    
    # Ejecutar la aplicación en modo desarrollo (debug)
    app.run(debug=True)
