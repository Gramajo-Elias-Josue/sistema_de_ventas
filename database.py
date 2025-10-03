import mysql.connector
from mysql.connector import Error
import os

class Database:
    def __init__(self):
        self.connection = None
    
    def connect(self):
        try:
            # Primero intentamos conectar a la base de datos
            try:
                self.connection = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="59775",
                    database="sistema_de_ventas"
                )
                print("Conexión exitosa a la base de datos")
                return self.connection
            except Error as e:
                # Si el error es que la base de datos no existe, la creamos
                if "Unknown database" in str(e):
                    print("La base de datos no existe. Creándola...")
                    self.crear_base_datos()
                    # Intentar conectar nuevamente después de crear la base de datos
                    self.connection = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="59775",
                        database="sistema_de_ventas"
                    )
                    print("Base de datos creada y conectada exitosamente")
                    return self.connection
                else:
                    raise e
        except Error as e:
            print(f"Error al conectar a MySQL: {e}")
            return None
    
    def crear_base_datos(self):
        """Crea la base de datos y todas las tablas necesarias con la estructura corregida"""
        try:
            # Conectar sin especificar base de datos
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="59775"
            )
            cursor = conn.cursor()
            
            # Crear la base de datos
            cursor.execute("CREATE DATABASE IF NOT EXISTS sistema_de_ventas")
            cursor.execute("USE sistema_de_ventas")
            
            # Crear tablas
            # Tabla de roles
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS roles (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL UNIQUE
            )
            """)
            
            # Tabla de permisos
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS permisos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                modulo VARCHAR(100) NOT NULL UNIQUE
            )
            """)
            
            # Tabla de usuarios
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(100) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL,
                id_rol INT NOT NULL,
                FOREIGN KEY (id_rol) REFERENCES roles(id)
            )
            """)
            
            # Tabla intermedia: permisos por usuario
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS permisos_usuario (
                id_usuario INT NOT NULL,
                id_permiso INT NOT NULL,
                PRIMARY KEY (id_usuario, id_permiso),
                FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE,
                FOREIGN KEY (id_permiso) REFERENCES permisos(id) ON DELETE CASCADE
            )
            """)
            
            # Tabla intermedia: permisos por rol
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS permisos_rol (
                id_rol INT NOT NULL,
                id_permiso INT NOT NULL,
                PRIMARY KEY (id_rol, id_permiso),
                FOREIGN KEY (id_rol) REFERENCES roles(id) ON DELETE CASCADE,
                FOREIGN KEY (id_permiso) REFERENCES permisos(id) ON DELETE CASCADE
            )
            """)
            
            # Insertar roles iniciales
            cursor.execute("""
            INSERT IGNORE INTO roles (nombre) VALUES 
            ('Administrador'),
            ('Vendedor'),
            ('Supervisor')
            """)
            
            # Insertar TODOS los permisos necesarios
            cursor.execute("""
            INSERT IGNORE INTO permisos (modulo) VALUES 
            ('ventas'),
            ('inventario'),
            ('clientes'),
            ('proveedores'),
            ('pedidos'),
            ('gastos'),
            ('estadisticas'),
            ('usuarios'),
            ('configuracion')
            """)
            
            # Obtener IDs de roles y permisos para las asignaciones
            cursor.execute("SELECT id, nombre FROM roles")
            roles = {nombre: id for id, nombre in cursor.fetchall()}
            
            cursor.execute("SELECT id, modulo FROM permisos")
            permisos = {modulo: id for id, modulo in cursor.fetchall()}
            
            # Asignar TODOS los permisos al Administrador
            for permiso_id in permisos.values():
                cursor.execute("""
                INSERT IGNORE INTO permisos_rol (id_rol, id_permiso) 
                VALUES (%s, %s)
                """, (roles['Administrador'], permiso_id))
            
            # Asignar permisos al Supervisor
            modulos_supervisor = ['ventas', 'inventario', 'clientes']
            for modulo in modulos_supervisor:
                cursor.execute("""
                INSERT IGNORE INTO permisos_rol (id_rol, id_permiso) 
                VALUES (%s, %s)
                """, (roles['Supervisor'], permisos[modulo]))
            
            # Asignar permisos al Vendedor (solo ventas)
            cursor.execute("""
            INSERT IGNORE INTO permisos_rol (id_rol, id_permiso) 
            VALUES (%s, %s)
            """, (roles['Vendedor'], permisos['ventas']))
            
            # Crear el resto de tablas del sistema
            # Tabla de clientes
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS clientes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                DNI VARCHAR(20) NOT NULL UNIQUE,
                celular VARCHAR(20) NOT NULL,
                direccion TEXT NOT NULL,
                correo VARCHAR(100) NOT NULL
            )
            """)
            
            # Tabla de proveedores
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS proveedores (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                identificacion VARCHAR(20) NOT NULL UNIQUE,
                celular VARCHAR(20) NOT NULL,
                direccion TEXT NOT NULL,
                correo VARCHAR(100) NOT NULL
            )
            """)
            
            # Tabla de categorías
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS categorias (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL UNIQUE
            )
            """)
            
            # Tabla de inventario
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS inventario (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                proveedor VARCHAR(100) NOT NULL,
                precio DECIMAL(10,2) NOT NULL,
                costo DECIMAL(10,2) NOT NULL,
                stock INT NOT NULL,
                categoria VARCHAR(100),
                CONSTRAINT chk_precio CHECK (precio >= 0),
                CONSTRAINT chk_costo CHECK (costo >= 0),
                CONSTRAINT chk_stock CHECK (stock >= 0)
            )
            """)
            
            # Tabla de pedidos
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS pedidos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                numero_pedido INT NOT NULL,
                proveedor VARCHAR(100) NOT NULL,
                producto VARCHAR(100) NOT NULL,
                cantidad INT NOT NULL,
                fecha DATE NOT NULL,
                hora TIME NOT NULL,
                precio DECIMAL(10,2) DEFAULT 0,
                costo DECIMAL(10,2) DEFAULT 0,
                CONSTRAINT chk_cantidad CHECK (cantidad > 0)
            )
            """)
            
            # Tabla de gastos
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS gastos (
                ID INT AUTO_INCREMENT PRIMARY KEY,
                concepto VARCHAR(255) NOT NULL,
                valor DECIMAL(10,2) NOT NULL,
                entidad VARCHAR(100) NOT NULL,
                fecha DATE NOT NULL,
                CONSTRAINT chk_valor CHECK (valor >= 0)
            )
            """)
            
            # Tabla de ventas
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS ventas (
                id INT AUTO_INCREMENT PRIMARY KEY,
                factura INT NOT NULL,
                cliente VARCHAR(100) NOT NULL,
                producto VARCHAR(100) NOT NULL,
                precio DECIMAL(10,2) NOT NULL,
                cantidad INT NOT NULL,
                total DECIMAL(10,2) NOT NULL,
                fecha DATE NOT NULL,
                hora TIME NOT NULL,
                costo DECIMAL(10,2) NOT NULL,
                cajero VARCHAR(100),
                CONSTRAINT chk_precio_venta CHECK (precio >= 0),
                CONSTRAINT chk_cantidad_venta CHECK (cantidad > 0),
                CONSTRAINT chk_total CHECK (total >= 0)
            )
            """)
            
            # Tabla de empresa (datos generales)
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS empresa (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(100),
                direccion TEXT,
                telefono VARCHAR(20),
                email VARCHAR(100),
                website VARCHAR(100)
            )
            """)
            
            conn.commit()
            print("Base de datos y tablas creadas correctamente con todos los módulos necesarios")
            
            return True
        except Error as e:
            print(f"Error al crear la base de datos: {e}")
            return False
        finally:
            if 'conn' in locals() and conn.is_connected():
                cursor.close()
                conn.close()
    
    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Conexión cerrada")

    def crear_permisos_iniciales(self):
        """Crea los permisos iniciales y los asocia a los roles"""
        try:
            conexion = self.connect()
            if not conexion:
                return False
            
            cursor = conexion.cursor()
            
            # Insertar permisos iniciales
            permisos = [
                ('ventas',),
                ('inventario',),
                ('clientes',),
                ('proveedores',),
                ('usuarios',),
                ('reportes',)
            ]
            
            cursor.executemany("INSERT IGNORE INTO permisos (modulo) VALUES (%s)", permisos)
            
            # Obtener IDs de permisos
            cursor.execute("SELECT id, modulo FROM permisos")
            permisos_dict = {row[1]: row[0] for row in cursor.fetchall()}
            
            # Insertar roles si no existen
            roles = ['Vendedor', 'Supervisor', 'Administrador']
            for rol in roles:
                cursor.execute("INSERT IGNORE INTO roles (nombre) VALUES (%s)", (rol,))
            
            # Obtener IDs de roles
            cursor.execute("SELECT id, nombre FROM roles")
            roles_dict = {row[1]: row[0] for row in cursor.fetchall()}
            
            # Asignar permisos por defecto a cada rol
            permisos_por_rol = {
                'Vendedor': ['ventas'],
                'Supervisor': ['ventas', 'inventario', 'clientes'],
                'Administrador': ['ventas', 'inventario', 'clientes', 'proveedores', 'usuarios', 'reportes']
            }
            
            # Limpiar tabla permisos_rol
            cursor.execute("DELETE FROM permisos_rol")
            
            # Insertar nuevos permisos por rol
            permisos_rol = []
            for rol, modulos in permisos_por_rol.items():
                rol_id = roles_dict[rol]
                for modulo in modulos:
                    permisos_rol.append((rol_id, permisos_dict[modulo]))
            
            cursor.executemany("INSERT INTO permisos_rol (id_rol, id_permiso) VALUES (%s, %s)", permisos_rol)
            
            conexion.commit()
            return True
            
        except Error as e:
            print(f"Error al crear permisos iniciales: {e}")
            return False
        finally:
            self.close()

    def obtener_permisos_usuario(self, id_usuario):
        """Obtiene los permisos de un usuario específico
        
        Primero obtiene los permisos individuales del usuario, y si no tiene permisos individuales,
        obtiene los permisos de su rol.
        """
        try:
            conexion = self.connect()
            if not conexion:
                return []
            
            cursor = conexion.cursor(dictionary=True)
            
            # Primero verificar si el usuario es Admin
            cursor.execute("""
                SELECT u.id, r.nombre as rol
                FROM usuarios u
                JOIN roles r ON u.id_rol = r.id
                WHERE u.id = %s
            """, (id_usuario,))
            
            usuario_info = cursor.fetchone()
            if not usuario_info:
                return []
                
            # Si es administrador, devolver todos los permisos
            if usuario_info['rol'] == 'Administrador':
                cursor.execute("SELECT modulo FROM permisos")
                return [row['modulo'] for row in cursor.fetchall()]
            
            # Verificar si el usuario tiene permisos individuales
            cursor.execute("""
                SELECT p.modulo 
                FROM permisos p 
                JOIN permisos_usuario pu ON p.id = pu.id_permiso 
                WHERE pu.id_usuario = %s
            """, (id_usuario,))
            
            permisos_individuales = [row['modulo'] for row in cursor.fetchall()]
            
            # Si tiene permisos individuales, devolverlos
            if permisos_individuales:
                return permisos_individuales
            
            # Si no tiene permisos individuales, devolver los permisos de su rol
            cursor.execute("""
                SELECT p.modulo 
                FROM permisos p 
                JOIN permisos_rol pr ON p.id = pr.id_permiso 
                JOIN roles r ON pr.id_rol = r.id 
                JOIN usuarios u ON u.id_rol = r.id 
                WHERE u.id = %s
            """, (id_usuario,))
            
            return [row['modulo'] for row in cursor.fetchall()]
            
        except Error as e:
            print(f"Error al obtener permisos: {e}")
            return []
        finally:
            self.close()

    def actualizar_permisos_usuario(self, id_usuario, permisos):
        """Actualiza los permisos de un usuario específico"""
        try:
            conexion = self.connect()
            if not conexion:
                return False
            
            cursor = conexion.cursor(dictionary=True)
            
            # Verificar si el usuario existe y no es administrador
            cursor.execute("""
                SELECT u.id, r.nombre as rol
                FROM usuarios u
                JOIN roles r ON u.id_rol = r.id
                WHERE u.id = %s
            """, (id_usuario,))
            
            usuario_info = cursor.fetchone()
            if not usuario_info:
                print(f"Error: Usuario con ID {id_usuario} no encontrado")
                return False
                
            # No permitir modificar permisos del administrador
            if usuario_info['rol'] == 'Administrador':
                print("No se pueden modificar los permisos del administrador")
                return False
            
            # Eliminar permisos existentes del usuario
            cursor.execute("DELETE FROM permisos_usuario WHERE id_usuario = %s", (id_usuario,))
            
            # Insertar nuevos permisos
            if permisos:
                # Obtener IDs de permisos
                cursor.execute("SELECT id, modulo FROM permisos")
                permisos_dict = {row['modulo']: row['id'] for row in cursor.fetchall()}
                
                # Preparar datos para inserción
                nuevos_permisos = []
                for modulo in permisos:
                    if modulo in permisos_dict:
                        nuevos_permisos.append((id_usuario, permisos_dict[modulo]))
                
                # Insertar nuevos permisos
                if nuevos_permisos:
                    cursor.executemany("INSERT INTO permisos_usuario (id_usuario, id_permiso) VALUES (%s, %s)", nuevos_permisos)
            
            conexion.commit()
            print(f"Permisos actualizados correctamente para el usuario {id_usuario}")
            return True
            
        except Error as e:
            print(f"Error al actualizar permisos: {e}")
            return False
        finally:
            self.close()

"""
-- Crear base de datos
CREATE DATABASE IF NOT EXISTS sistema_de_ventas;
USE sistema_de_ventas;

-- Tabla de roles
CREATE TABLE roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
);

-- Tabla de permisos
CREATE TABLE permisos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    modulo VARCHAR(100) NOT NULL
);

-- Tabla de usuarios
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    id_rol INT NOT NULL,
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_rol) REFERENCES roles(id)
);

-- Tabla intermedia: permisos por usuario (relación N:N)
CREATE TABLE permisos_usuario (
    id_usuario INT NOT NULL,
    id_permiso INT NOT NULL,
    PRIMARY KEY (id_usuario, id_permiso),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id),
    FOREIGN KEY (id_permiso) REFERENCES permisos(id)
);

-- Tabla intermedia: permisos por rol (relación N:N)
CREATE TABLE permisos_rol (
    id_rol INT NOT NULL,
    id_permiso INT NOT NULL,
    PRIMARY KEY (id_rol, id_permiso),
    FOREIGN KEY (id_rol) REFERENCES roles(id),
    FOREIGN KEY (id_permiso) REFERENCES permisos(id)
);

-- Insertar permisos iniciales
INSERT IGNORE INTO permisos (modulo) VALUES
('ventas'),
('inventario'),
('clientes'),
('proveedores'),
('usuarios'),
('reportes');

-- Insertar roles iniciales
INSERT IGNORE INTO roles (nombre) VALUES
('Vendedor'),
('Supervisor'),
('Administrador');

-- Asignar permisos por defecto a cada rol
INSERT IGNORE INTO permisos_rol (id_rol, id_permiso)
SELECT r.id, p.id
FROM roles r
JOIN permisos p ON CASE
    WHEN r.nombre = 'Vendedor' THEN p.modulo IN ('ventas')
    WHEN r.nombre = 'Supervisor' THEN p.modulo IN ('ventas', 'inventario', 'clientes')
    WHEN r.nombre = 'Administrador' THEN p.modulo IN ('ventas', 'inventario', 'clientes', 'proveedores', 'usuarios', 'reportes')
END;

-- Tabla de usuarios
CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL,
    id_rol INT,
	FOREIGN KEY (id_rol) REFERENCES roles(id)
  -- texto, aunque puedes asociarlo a roles.id si quieres forzar relación
);

-- Tabla de clientes
CREATE TABLE clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    DNI VARCHAR(20) NOT NULL,
    celular VARCHAR(20) NOT NULL,
    direccion TEXT NOT NULL,
    correo VARCHAR(100) NOT NULL
);

-- Tabla de proveedores
CREATE TABLE proveedores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    identificacion VARCHAR(20) NOT NULL,
    celular VARCHAR(20) NOT NULL,
    direccion TEXT NOT NULL,
    correo VARCHAR(100) NOT NULL
);

-- Tabla de categorías
CREATE TABLE categorias (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
);

-- Tabla de inventario
CREATE TABLE inventario (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    proveedor VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    costo DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL,
    categoria VARCHAR(100)
    -- Nota: se elimina campo 'sucursal'
);

-- Tabla de pedidos
CREATE TABLE pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero_pedido INT NOT NULL,
    proveedor VARCHAR(100) NOT NULL,
    producto VARCHAR(100) NOT NULL,
    cantidad INT NOT NULL,
    fecha DATE NOT NULL,
    hora TIME NOT NULL,
    precio DECIMAL(10,2) DEFAULT 0,
    costo DECIMAL(10,2) DEFAULT 0
);

-- Tabla de gastos
CREATE TABLE gastos (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    concepto VARCHAR(255) NOT NULL,
    valor DECIMAL(10,2) NOT NULL,
    entidad VARCHAR(100) NOT NULL,
    fecha DATE NOT NULL
);

-- Tabla de ventas
CREATE TABLE ventas (
    factura INT NOT NULL,
    cliente VARCHAR(100) NOT NULL,
    producto VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    cantidad INT NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    fecha DATE NOT NULL,
    hora TIME NOT NULL,
    costo DECIMAL(10,2) NOT NULL,
    cajero VARCHAR(100)
);

-- Tabla de empresa (datos generales)
CREATE TABLE empresa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    direccion TEXT,
    telefono VARCHAR(20),
    email VARCHAR(100),
    website VARCHAR(100)
);

-- Insertar los módulos/ventanas del sistema
INSERT INTO permisos (modulo) VALUES 
('ventas'),
('inventario'),
('clientes'),
('proveedor'), 
('pedidos'),
('gastos'),
('estadisticas'),
('usuarios'),
('configuracion');

-- Crear roles si no existen
INSERT INTO roles (nombre) VALUES 
('Administrador'),
('Vendedor')
ON DUPLICATE KEY UPDATE nombre=nombre;

-- Ahora asignamos TODOS los permisos al Administrador
INSERT INTO permisos_rol (id_rol, id_permiso)
SELECT r.id, p.id 
FROM roles r, permisos p 
WHERE r.nombre = 'Administrador'
ON DUPLICATE KEY UPDATE id_rol=id_rol;

-- Asignar permisos a Vendedor (solo ventas)
INSERT INTO permisos_rol (id_rol, id_permiso)
SELECT r.id, p.id 
FROM roles r, permisos p 
WHERE r.nombre = 'Vendedor' AND p.modulo = 'ventas'
ON DUPLICATE KEY UPDATE id_rol=id_rol;
"""
