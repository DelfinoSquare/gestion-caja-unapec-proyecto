from flask_mysqldb import MySQL
import MySQLdb.cursors
import json

class DatabaseManager:
    def __init__(self, mysql):
        self.mysql = mysql

    def execute_query(self, query, params=None, fetchone=False, fetchall=False):
        cursor = self.mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute(query, params or ())
        
        if fetchone:
            result = cursor.fetchone()
        elif fetchall:
            result = cursor.fetchall()
        else:
            result = None
        
        self.mysql.connection.commit()
        cursor.close()
        
        return result

    # CRUD para Tipos de Documento
    def get_tipos_documento(self):
        return self.execute_query("SELECT * FROM tipos_documento WHERE activo = TRUE", fetchall=True)

    def add_tipo_documento(self, nombre, descripcion):
        return self.execute_query(
            "INSERT INTO tipos_documento (nombre, descripcion) VALUES (%s, %s)",
            (nombre, descripcion)
        )

    def update_tipo_documento(self, id, nombre, descripcion):
        return self.execute_query(
            "UPDATE tipos_documento SET nombre = %s, descripcion = %s WHERE id = %s",
            (nombre, descripcion, id)
        )

    def delete_tipo_documento(self, id):
        return self.execute_query(
            "UPDATE tipos_documento SET activo = FALSE WHERE id = %s", (id,)
        )

    # CRUD para Servicios
    def get_servicios(self):
        return self.execute_query("SELECT * FROM servicios WHERE activo = TRUE", fetchall=True)

    def add_servicio(self, nombre, precio, descripcion):
        return self.execute_query(
            "INSERT INTO servicios (nombre, precio, descripcion) VALUES (%s, %s, %s)",
            (nombre, precio, descripcion)
        )

    def update_servicio(self, id, nombre, precio, descripcion):
        return self.execute_query(
            "UPDATE servicios SET nombre = %s, precio = %s, descripcion = %s WHERE id = %s",
            (nombre, precio, descripcion, id)
        )

    def delete_servicio(self, id):
        return self.execute_query(
            "UPDATE servicios SET activo = FALSE WHERE id = %s", (id,)
        )

    # CRUD para Formas de Pago
    def get_formas_pago(self):
        return self.execute_query("SELECT * FROM formas_pago WHERE activo = TRUE", fetchall=True)

    def add_forma_pago(self, nombre, descripcion):
        return self.execute_query(
            "INSERT INTO formas_pago (nombre, descripcion) VALUES (%s, %s)",
            (nombre, descripcion)
        )

    def update_forma_pago(self, id, nombre, descripcion):
        return self.execute_query(
            "UPDATE formas_pago SET nombre = %s, descripcion = %s WHERE id = %s",
            (nombre, descripcion, id)
        )

    def delete_forma_pago(self, id):
        return self.execute_query(
            "UPDATE formas_pago SET activo = FALSE WHERE id = %s", (id,)
        )

    # CRUD para Modalidades de Pago
    def get_modalidades_pago(self):
        return self.execute_query("SELECT * FROM modalidades_pago WHERE activo = TRUE", fetchall=True)

    def add_modalidad_pago(self, nombre, numero_cuotas, descripcion):
        return self.execute_query(
            "INSERT INTO modalidades_pago (nombre, numero_cuotas, descripcion) VALUES (%s, %s, %s)",
            (nombre, numero_cuotas, descripcion)
        )

    def update_modalidad_pago(self, id, nombre, numero_cuotas, descripcion):
        return self.execute_query(
            "UPDATE modalidades_pago SET nombre = %s, numero_cuotas = %s, descripcion = %s WHERE id = %s",
            (nombre, numero_cuotas, descripcion, id)
        )

    def delete_modalidad_pago(self, id):
        return self.execute_query(
            "UPDATE modalidades_pago SET activo = FALSE WHERE id = %s", (id,)
        )

    # CRUD para Clientes
    def get_clientes(self):
        return self.execute_query("SELECT * FROM clientes WHERE activo = TRUE", fetchall=True)

    def add_cliente(self, nombre, email, telefono, direccion, matricula):
        return self.execute_query(
            "INSERT INTO clientes (nombre, email, telefono, direccion, matricula) VALUES (%s, %s, %s, %s, %s)",
            (nombre, email, telefono, direccion, matricula)
        )

    def update_cliente(self, id, nombre, email, telefono, direccion, matricula):
        return self.execute_query(
            "UPDATE clientes SET nombre = %s, email = %s, telefono = %s, direccion = %s, matricula = %s WHERE id = %s",
            (nombre, email, telefono, direccion, matricula, id)
        )

    def delete_cliente(self, id):
        return self.execute_query(
            "UPDATE clientes SET activo = FALSE WHERE id = %s", (id,)
        )

    # CRUD para Empleados
    def get_empleados(self):
        return self.execute_query("SELECT * FROM empleados WHERE activo = TRUE", fetchall=True)

    def add_empleado(self, nombre, email, telefono, puesto, usuario, password):
        return self.execute_query(
            "INSERT INTO empleados (nombre, email, telefono, puesto, usuario, password) VALUES (%s, %s, %s, %s, %s, %s)",
            (nombre, email, telefono, puesto, usuario, password)
        )

    def update_empleado(self, id, nombre, email, telefono, puesto, usuario):
        return self.execute_query(
            "UPDATE empleados SET nombre = %s, email = %s, telefono = %s, puesto = %s, usuario = %s WHERE id = %s",
            (nombre, email, telefono, puesto, usuario, id)
        )

    def delete_empleado(self, id):
        return self.execute_query(
            "UPDATE empleados SET activo = FALSE WHERE id = %s", (id,)
        )