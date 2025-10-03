import customtkinter as ctk
import bcrypt
from tkinter import messagebox
from config import *
from database import Database
from utils import cargar_icono

class Login(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.iconos = self.cargar_iconos()
        
        # Configurar widgets
        self.widgets()
        
        # Verificar y crear admin por defecto si no existe
        self.verificar_crear_admin()
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Reiniciar el formulario al inicio
        self.reiniciar_formulario()

    def cargar_iconos(self):
        """Carga todos los iconos necesarios"""
        return {
            'mostrar_password': cargar_icono("mostrar_password.png", 20, 20),
            'ocultar_password': cargar_icono("ocultar_password.png", 20, 20),
            'usuario': cargar_icono("usuarios.png", 20, 20),
            'logo': cargar_icono("logo.png", 200, 200, "img")
        }
    
    def verificar_crear_admin(self):
        """Verifica si existe un usuario con rol administrador y lo crea si no existe"""
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                # 1. Verificar si existe el rol Administrador
                cursor.execute("SELECT id FROM roles WHERE nombre = 'Administrador'")
                rol_admin = cursor.fetchone()
                
                if not rol_admin:
                    # Crear rol Administrador si no existe
                    cursor.execute("INSERT INTO roles (nombre) VALUES ('Administrador')")
                    conexion.commit()
                    rol_admin_id = cursor.lastrowid
                    
                    # Asignar todos los permisos al rol Administrador
                    cursor.execute("SELECT id FROM permisos")
                    permisos = cursor.fetchall()
                    for permiso in permisos:
                        cursor.execute(
                            "INSERT INTO permisos_rol (id_rol, id_permiso) VALUES (%s, %s)",
                            (rol_admin_id, permiso['id'])
                        )
                    conexion.commit()
                    print("Rol Administrador creado con todos los permisos")
                else:
                    rol_admin_id = rol_admin['id']
                
                # 2. Verificar si existe algún usuario con rol Administrador
                cursor.execute(
                    """SELECT u.id 
                    FROM usuarios u
                    JOIN roles r ON u.id_rol = r.id
                    WHERE r.nombre = 'Administrador'"""
                )
                if not cursor.fetchone():
                    # Crear usuario admin por defecto
                    password = "admin"
                    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
                    hashed_str = hashed.decode('utf-8')
                    
                    try:
                        cursor.execute(
                            "INSERT INTO usuarios (username, password, id_rol) VALUES (%s, %s, %s)",
                            ("Admin", hashed_str, rol_admin_id)
                        )
                        admin_id = cursor.lastrowid  # Obtener el ID del usuario recién creado
                        conexion.commit()
                        print("Usuario administrador creado correctamente con credenciales: Admin/admin")
                        
                        # Asignar todos los permisos al usuario Admin
                        cursor.execute("SELECT id FROM permisos")
                        permisos = cursor.fetchall()
                        
                        for permiso in permisos:
                            cursor.execute(
                                "INSERT INTO permisos_usuario (id_usuario, id_permiso) VALUES (%s, %s)",
                                (admin_id, permiso['id'])
                            )
                        conexion.commit()
                    except Exception as e:
                        print(f"Error al crear usuario administrador: {e}")
                        # Intentar con una consulta más simple si la tabla tiene menos campos
                        try:
                            cursor.execute(
                                "DESCRIBE usuarios"
                            )
                            columnas = [col['Field'] for col in cursor.fetchall()]
                            print(f"Columnas en tabla usuarios: {columnas}")
                            
                            # Si la tabla solo tiene los campos básicos
                            if all(campo in columnas for campo in ['username', 'password', 'id_rol']):
                                cursor.execute(
                                    "INSERT INTO usuarios (username, password, id_rol) VALUES (%s, %s, %s)",
                                    ("Admin", hashed_str, rol_admin_id)
                                )
                                conexion.commit()
                                print("Usuario administrador creado con campos básicos")
                        except Exception as e2:
                            print(f"Error al intentar alternativa: {e2}")
                    
            except Exception as e:
                print(f"Error al verificar admin: {e}")
            finally:
                db.close()

    def alternar_visibilidad_password(self):
        """Alterna entre mostrar y ocultar la contraseña"""
        if self.entrada_password.cget('show') == '':
            self.entrada_password.configure(show='*')
            self.boton_mostrar_password.configure(image=self.iconos['mostrar_password'])
        else:
            self.entrada_password.configure(show='')
            self.boton_mostrar_password.configure(image=self.iconos['ocultar_password'])
    
    def validar_usuario(self, usuario, password):
        """Valida las credenciales en la base de datos con hasheo"""
        db = Database()
        conexion = db.connect()
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                query = """SELECT u.id, u.username, u.password, r.nombre AS rol 
                        FROM usuarios u
                        JOIN roles r ON u.id_rol = r.id
                        WHERE BINARY u.username = %s"""
                
                cursor.execute(query, (usuario,))
                usuario_db = cursor.fetchone()
                
                if usuario_db:
                    stored_password = usuario_db['password'].encode('utf-8')
                    if bcrypt.checkpw(password.encode('utf-8'), stored_password):
                        return usuario_db
                
                return None
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al conectar con la base de datos: {e}")
                return None
            finally:
                db.close()
        return None

    def _iniciar_sesion(self, event=None):
        """Maneja el proceso de login con validación de entrada"""
        usuario = self.entrada_usuario.get().strip()
        password = self.entrada_password.get()

        # Validar campos vacíos
        if not usuario or not password:
            messagebox.showerror("Error", "Por favor complete todos los campos")
            return

        # Validación especial para el usuario admin
        is_admin = usuario.lower() == 'admin'
        
        # Validar formato de usuario
        if not self.validar_formato_usuario(usuario):
            messagebox.showerror(
                "Error", 
                f"Nombre de usuario inválido.\n"
                f"Debe tener entre {LONGITUD_MIN_USER} y {LONGITUD_MAX_USER} caracteres.\n"
                f"Solo se permiten letras, números, guiones (-), guiones bajos (_) y puntos (.)"
            )
            return

        # Validar formato de contraseña (reglas relajadas para admin)
        if not is_admin and not self.validar_formato_password(password):
            messagebox.showerror(
                "Error",
                f"Contraseña inválida.\n"
                f"Debe tener entre {LONGITUD_MIN_PASS} y {LONGITUD_MAX_PASS} caracteres.\n"
                f"Debe contener al menos una mayúscula, una minúscula y un número."
            )
            return


        usuario_validado = self.validar_usuario(usuario, password)
        if usuario_validado:
            # Guardar información del usuario en el controlador
            self.controller.usuario_actual = {
                'id': usuario_validado['id'],
                'username': usuario_validado['username'],
                'rol': usuario_validado['rol']
            }
            
            # Reiniciar el formulario completamente
            self.reiniciar_formulario()
            
            # Mostrar mensaje de bienvenida
            messagebox.showinfo(
                "Bienvenido", 
                f"Bienvenido {usuario_validado['username']}.\nAccediendo como: {usuario_validado['rol']}"
            )
            
            # Redireccionar al contenedor principal
            self.controller.show_frame("Container")
            
            # Inicializar la ventana según el rol
            container_frame = self.controller.frames["Container"]
            container_frame.mostrar_ventana_inicial()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos")
            self.entrada_password.delete(0, ctk.END)
    
    def reiniciar_formulario(self):
        """Reinicia completamente el formulario de login a su estado inicial"""
        # Limpiar campos de entrada
        if hasattr(self, 'entrada_usuario'):
            self.entrada_usuario.delete(0, ctk.END)
        
        if hasattr(self, 'entrada_password'):
            self.entrada_password.delete(0, ctk.END)
            # Asegurar que la contraseña esté oculta
            self.entrada_password.configure(show='*')
        
        # Restaurar el botón de mostrar contraseña a su estado inicial
        if hasattr(self, 'boton_mostrar_password') and self.iconos.get('mostrar_password'):
            self.boton_mostrar_password.configure(image=self.iconos['mostrar_password'])
        
        # Enfocar el campo de usuario
        if hasattr(self, 'entrada_usuario'):
            self.entrada_usuario.focus_set()
    
    def validar_formato_usuario(self, usuario):
        """Valida que el nombre de usuario cumpla con los requisitos"""
        if len(usuario) < LONGITUD_MIN_USER or len(usuario) > LONGITUD_MAX_USER:
            return False
        
        if not all(c in CARACTERES_PERMITIDOS_USER for c in usuario):
            return False
        
        if usuario.startswith(('.', '-', '_')) or usuario.endswith(('.', '-', '_')):
            return False
        
        if '..' in usuario or '--' in usuario or '__' in usuario:
            return False
        
        return True

    def validar_formato_password(self, password):
        """Valida que la contraseña cumpla con los requisitos básicos"""
        if len(password) < LONGITUD_MIN_PASS or len(password) > LONGITUD_MAX_PASS:
            return False
        
        # Para el admin, solo validar longitud
        if self.entrada_usuario.get().strip().lower() == 'admin':
            return True
            
        # Para otros usuarios, validar complejidad
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        
        return has_upper and has_lower and has_digit

    def configurar_validacion_tiempo_real(self):
        """Configura validación en tiempo real para los campos"""
        validador_user = (self.register(self.validar_entrada_usuario), '%P')
        self.entrada_usuario.configure(validate='key', validatecommand=validador_user)
        
        validador_pass = (self.register(self.validar_entrada_password), '%P')
        self.entrada_password.configure(validate='key', validatecommand=validador_pass)

    def validar_entrada_usuario(self, nuevo_texto):
        """Valida el texto del usuario mientras escribe"""
        if len(nuevo_texto) > LONGITUD_MAX_USER:
            return False
        return all(c in CARACTERES_PERMITIDOS_USER for c in nuevo_texto)

    def validar_entrada_password(self, nuevo_texto):
        """Valida el texto de la contraseña mientras escribe"""
        # Solo validar longitud para no entorpecer la escritura
        return len(nuevo_texto) <= LONGITUD_MAX_PASS

    def widgets(self):
        """Configura la interfaz gráfica"""
        self.configure(fg_color=COLOR_FONDO_FORMULARIOS, corner_radius=0)
        
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        frame_login = ctk.CTkFrame(
            container,
            bg_color=COLOR_FONDO_FORMULARIOS,
            fg_color=COLOR_AZUL_OSCURO,
            border_width=1,
            corner_radius=12,
            border_color=COLOR_BORDE,
            width=400,
            height=560
        )
        frame_login.grid(row=0, column=0, sticky="", padx=20, pady=20)

        # Logo
        self.imagen_logo = cargar_icono("logo.png", 200, 200, "img")
        if self.imagen_logo:
            self.label_logo = ctk.CTkLabel(frame_login, image=self.imagen_logo, text="")
            self.label_logo.place(x=100, y=30)

        # Campos de usuario
        label_usuario = ctk.CTkLabel(
            frame_login, 
            text="Nombre de Usuario", 
            font=FUENTE_NORMAL_BOLD, 
            text_color=COLOR_TEXTO_CLARO
        )
        label_usuario.place(x=100, y=260)

        frame_usuario = ctk.CTkFrame(
            frame_login,
            bg_color=COLOR_TRANSPARENTE,
            fg_color=COLOR_TRANSPARENTE,
            width=240,
            height=40
        )
        frame_usuario.place(x=80, y=290)

        self.entrada_usuario = ctk.CTkEntry(
            frame_usuario,
            font=FUENTE_NORMAL,
            width=240,
            height=40,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            border_width=2,
            placeholder_text="Usuario"
        )
        self.entrada_usuario.pack(side="left")
        self.entrada_usuario.bind("<Return>", lambda e: self.entrada_password.focus())

        if self.iconos['usuario']:
            label_icono_usuario = ctk.CTkLabel(
                frame_usuario,
                text="",
                image=self.iconos['usuario'],
                width=30,
                height=30
            )
            label_icono_usuario.pack(side="left", padx=(5, 0))

        # Campos de contraseña
        label_password = ctk.CTkLabel(
            frame_login, 
            text="Contraseña", 
            font=FUENTE_NORMAL_BOLD, 
            text_color=COLOR_TEXTO_CLARO
        )
        label_password.place(x=100, y=340)

        frame_password = ctk.CTkFrame(
            frame_login,
            bg_color=COLOR_TRANSPARENTE,
            fg_color=COLOR_TRANSPARENTE,
            width=240,
            height=40
        )
        frame_password.place(x=80, y=370)

        self.entrada_password = ctk.CTkEntry(
            frame_password,
            font=FUENTE_NORMAL,
            width=240,
            height=40,
            show="*",
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            border_width=2,
            placeholder_text="Contraseña"
        )
        self.entrada_password.pack(side="left")

        if self.iconos['mostrar_password'] and self.iconos['ocultar_password']:
            self.boton_mostrar_password = ctk.CTkButton(
                frame_password,
                text="",
                width=30,
                height=30,
                image=self.iconos['mostrar_password'],
                fg_color=COLOR_TRANSPARENTE,
                hover_color=COLOR_AZUL_OSCURO_HOVER,
                command=self.alternar_visibilidad_password
            )
            self.boton_mostrar_password.pack(side="left", padx=(5, 0))

        self.entrada_password.bind("<Return>", self._iniciar_sesion)

        # Configurar validación en tiempo real
        self.configurar_validacion_tiempo_real()

        # Botones
        boton_iniciar = ctk.CTkButton(
            frame_login,
            text="Iniciar Sesión",
            font=FUENTE_NORMAL_BOLD,
            width=150,
            height=40,
            fg_color=COLOR_VERDE,
            text_color=COLOR_TEXTO_CLARO,
            hover_color=COLOR_VERDE_HOVER,
            corner_radius=8,
            command=self._iniciar_sesion
        )
        boton_iniciar.place(x=125, y=425)