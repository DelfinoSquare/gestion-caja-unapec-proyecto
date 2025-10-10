from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_mysqldb import MySQL
from config import Config
from models import DatabaseManager
import MySQLdb

app = Flask(__name__)
app.config.from_object(Config)

mysql = MySQL(app)
db = DatabaseManager(mysql)

# Datos iniciales para poblar la base de datos
def inicializar_datos():
    try:
        # Tipos de Documento
        tipos_documento = [
            ('Recibo de Ingreso', 'Documento que acredita el ingreso de dinero'),
            ('Nota Crédito', 'Documento que acredita un crédito a favor del cliente'),
            ('Nota Débito', 'Documento que acredita un débito a favor de la institución')
        ]
        
        for nombre, descripcion in tipos_documento:
            db.execute_query(
                "INSERT IGNORE INTO tipos_documento (nombre, descripcion) VALUES (%s, %s)",
                (nombre, descripcion)
            )
        
        # Servicios
        servicios = [
            ('Colegiatura', 5000.00, 'Pago de colegiatura mensual'),
            ('Reingreso', 1000.00, 'Costo por proceso de reingreso'),
            ('Inglés', 3000.00, 'Pago del programa de inglés'),
            ('Matrícula', 2000.00, 'Costo de matrícula por semestre')
        ]
        
        for nombre, precio, descripcion in servicios:
            db.execute_query(
                "INSERT IGNORE INTO servicios (nombre, precio, descripcion) VALUES (%s, %s, %s)",
                (nombre, precio, descripcion)
            )
        
        # Formas de Pago
        formas_pago = [
            ('Al contado', 'Pago en efectivo'),
            ('A crédito', 'Pago a crédito'),
            ('T-Pago', 'Pago mediante T-Pago'),
            ('Página Web', 'Pago mediante la página web')
        ]
        
        for nombre, descripcion in formas_pago:
            db.execute_query(
                "INSERT IGNORE INTO formas_pago (nombre, descripcion) VALUES (%s, %s)",
                (nombre, descripcion)
            )
        
        # Modalidades de Pago
        modalidades_pago = [
            ('Pago total', 1, 'Pago completo en una sola exhibición'),
            ('2 cuotas', 2, 'Pago en dos cuotas mensuales'),
            ('4 cuotas', 4, 'Pago en cuatro cuotas mensuales'),
            ('6 cuotas', 6, 'Pago en seis cuotas mensuales')
        ]
        
        for nombre, cuotas, descripcion in modalidades_pago:
            db.execute_query(
                "INSERT IGNORE INTO modalidades_pago (nombre, numero_cuotas, descripcion) VALUES (%s, %s, %s)",
                (nombre, cuotas, descripcion)
            )
        
        print("Datos iniciales insertados correctamente")
    except Exception as e:
        print(f"Error al insertar datos iniciales: {e}")

# Rutas principales
@app.route('/')
def index():
    return render_template('index.html')

# Rutas para Tipos de Documento
@app.route('/tipos-documento')
def tipos_documento():
    tipos = db.get_tipos_documento()
    return render_template('tipos_documento.html', tipos=tipos)

@app.route('/api/tipos-documento', methods=['POST'])
def add_tipo_documento():
    try:
        data = request.get_json()
        if not data or 'nombre' not in data:
            return jsonify({'success': False, 'error': 'Nombre es requerido'}), 400
        
        nombre = data['nombre'].strip()
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        db.add_tipo_documento(nombre, descripcion)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/tipos-documento/<int:id>', methods=['PUT'])
def update_tipo_documento(id):
    try:
        data = request.get_json()
        if not data or 'nombre' not in data:
            return jsonify({'success': False, 'error': 'Nombre es requerido'}), 400
        
        nombre = data['nombre'].strip()
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        db.update_tipo_documento(id, nombre, descripcion)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/tipos-documento/<int:id>', methods=['DELETE'])
def delete_tipo_documento(id):
    try:
        db.delete_tipo_documento(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Rutas para Servicios
@app.route('/servicios')
def servicios():
    servicios_list = db.get_servicios()
    return render_template('servicios.html', servicios=servicios_list)

@app.route('/api/servicios', methods=['POST'])
def add_servicio():
    try:
        data = request.get_json()
        if not data or 'nombre' not in data or 'precio' not in data:
            return jsonify({'success': False, 'error': 'Nombre y precio son requeridos'}), 400
        
        nombre = data['nombre'].strip()
        precio = float(data['precio'])
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        if precio <= 0:
            return jsonify({'success': False, 'error': 'El precio debe ser mayor a 0'}), 400
        
        db.add_servicio(nombre, precio, descripcion)
        return jsonify({'success': True})
    except ValueError:
        return jsonify({'success': False, 'error': 'Precio debe ser un número válido'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/servicios/<int:id>', methods=['PUT'])
def update_servicio(id):
    try:
        data = request.get_json()
        if not data or 'nombre' not in data or 'precio' not in data:
            return jsonify({'success': False, 'error': 'Nombre y precio son requeridos'}), 400
        
        nombre = data['nombre'].strip()
        precio = float(data['precio'])
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        if precio <= 0:
            return jsonify({'success': False, 'error': 'El precio debe ser mayor a 0'}), 400
        
        db.update_servicio(id, nombre, precio, descripcion)
        return jsonify({'success': True})
    except ValueError:
        return jsonify({'success': False, 'error': 'Precio debe ser un número válido'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/servicios/<int:id>', methods=['DELETE'])
def delete_servicio(id):
    try:
        db.delete_servicio(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Rutas para Formas de Pago
@app.route('/formas-pago')
def formas_pago():
    formas = db.get_formas_pago()
    return render_template('formas_pago.html', formas=formas)

@app.route('/api/formas-pago', methods=['POST'])
def add_forma_pago():
    try:
        data = request.get_json()
        if not data or 'nombre' not in data:
            return jsonify({'success': False, 'error': 'Nombre es requerido'}), 400
        
        nombre = data['nombre'].strip()
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        db.add_forma_pago(nombre, descripcion)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/formas-pago/<int:id>', methods=['PUT'])
def update_forma_pago(id):
    try:
        data = request.get_json()
        if not data or 'nombre' not in data:
            return jsonify({'success': False, 'error': 'Nombre es requerido'}), 400
        
        nombre = data['nombre'].strip()
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        db.update_forma_pago(id, nombre, descripcion)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/formas-pago/<int:id>', methods=['DELETE'])
def delete_forma_pago(id):
    try:
        db.delete_forma_pago(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Rutas para Modalidades de Pago
@app.route('/modalidades-pago')
def modalidades_pago():
    modalidades = db.get_modalidades_pago()
    return render_template('modalidades_pago.html', modalidades=modalidades)

@app.route('/api/modalidades-pago', methods=['POST'])
def add_modalidad_pago():
    try:
        data = request.get_json()
        if not data or 'nombre' not in data or 'numero_cuotas' not in data:
            return jsonify({'success': False, 'error': 'Nombre y número de cuotas son requeridos'}), 400
        
        nombre = data['nombre'].strip()
        numero_cuotas = int(data['numero_cuotas'])
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        if numero_cuotas <= 0:
            return jsonify({'success': False, 'error': 'El número de cuotas debe ser mayor a 0'}), 400
        
        db.add_modalidad_pago(nombre, numero_cuotas, descripcion)
        return jsonify({'success': True})
    except ValueError:
        return jsonify({'success': False, 'error': 'Número de cuotas debe ser un número válido'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/modalidades-pago/<int:id>', methods=['PUT'])
def update_modalidad_pago(id):
    try:
        data = request.get_json()
        if not data or 'nombre' not in data or 'numero_cuotas' not in data:
            return jsonify({'success': False, 'error': 'Nombre y número de cuotas son requeridos'}), 400
        
        nombre = data['nombre'].strip()
        numero_cuotas = int(data['numero_cuotas'])
        descripcion = data.get('descripcion', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        if numero_cuotas <= 0:
            return jsonify({'success': False, 'error': 'El número de cuotas debe ser mayor a 0'}), 400
        
        db.update_modalidad_pago(id, nombre, numero_cuotas, descripcion)
        return jsonify({'success': True})
    except ValueError:
        return jsonify({'success': False, 'error': 'Número de cuotas debe ser un número válido'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/modalidades-pago/<int:id>', methods=['DELETE'])
def delete_modalidad_pago(id):
    try:
        db.delete_modalidad_pago(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Rutas para Clientes
@app.route('/clientes')
def clientes():
    clientes_list = db.get_clientes()
    return render_template('clientes.html', clientes=clientes_list)

@app.route('/api/clientes', methods=['POST'])
def add_cliente():
    try:
        data = request.get_json()
        if not data or 'nombre' not in data:
            return jsonify({'success': False, 'error': 'Nombre es requerido'}), 400
        
        nombre = data['nombre'].strip()
        email = data.get('email', '').strip()
        telefono = data.get('telefono', '').strip()
        direccion = data.get('direccion', '').strip()
        matricula = data.get('matricula', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        db.add_cliente(nombre, email, telefono, direccion, matricula)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/clientes/<int:id>', methods=['PUT'])
def update_cliente(id):
    try:
        data = request.get_json()
        if not data or 'nombre' not in data:
            return jsonify({'success': False, 'error': 'Nombre es requerido'}), 400
        
        nombre = data['nombre'].strip()
        email = data.get('email', '').strip()
        telefono = data.get('telefono', '').strip()
        direccion = data.get('direccion', '').strip()
        matricula = data.get('matricula', '').strip()
        
        if not nombre:
            return jsonify({'success': False, 'error': 'Nombre no puede estar vacío'}), 400
        
        db.update_cliente(id, nombre, email, telefono, direccion, matricula)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/clientes/<int:id>', methods=['DELETE'])
def delete_cliente(id):
    try:
        db.delete_cliente(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Rutas para Empleados
@app.route('/empleados')
def empleados():
    empleados_list = db.get_empleados()
    return render_template('empleados.html', empleados=empleados_list)

@app.route('/api/empleados', methods=['POST'])
def add_empleado():
    try:
        data = request.get_json()
        if not data or 'nombre' not in data or 'usuario' not in data or 'password' not in data:
            return jsonify({'success': False, 'error': 'Nombre, usuario y password son requeridos'}), 400
        
        nombre = data['nombre'].strip()
        email = data.get('email', '').strip()
        telefono = data.get('telefono', '').strip()
        puesto = data.get('puesto', '').strip()
        usuario = data['usuario'].strip()
        password = data['password'].strip()
        
        if not nombre or not usuario or not password:
            return jsonify({'success': False, 'error': 'Nombre, usuario y password no pueden estar vacíos'}), 400
        
        db.add_empleado(nombre, email, telefono, puesto, usuario, password)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/empleados/<int:id>', methods=['PUT'])
def update_empleado(id):
    try:
        data = request.get_json()
        if not data or 'nombre' not in data or 'usuario' not in data:
            return jsonify({'success': False, 'error': 'Nombre y usuario son requeridos'}), 400
        
        nombre = data['nombre'].strip()
        email = data.get('email', '').strip()
        telefono = data.get('telefono', '').strip()
        puesto = data.get('puesto', '').strip()
        usuario = data['usuario'].strip()
        
        if not nombre or not usuario:
            return jsonify({'success': False, 'error': 'Nombre y usuario no pueden estar vacíos'}), 400
        
        db.update_empleado(id, nombre, email, telefono, puesto, usuario)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/empleados/<int:id>', methods=['DELETE'])
def delete_empleado(id):
    try:
        db.delete_empleado(id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    with app.app_context():
        inicializar_datos()
    app.run(debug=True)