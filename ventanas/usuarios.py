import customtkinter as ctk
from tkinter import ttk, messagebox
import datetime
import bcrypt
from config import *
from utils import cargar_icono, actualizar_hora_y_fecha, centrar_ventana, configurar_icono_ventana
from database import Database

class Usuarios(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.iconos = {}
        self.cargar_todos_los_iconos()
        self.widgets()
        self.cargar_usuarios()
    
    def cargar_todos_los_iconos(self):
        """Carga todos los iconos desde la carpeta 'iconos' con tamaños personalizados"""
        mapeo_iconos = {
            # Iconos para botones (más grandes)
            "agregar_usuario": ("agregar_usuario.png", 32, 32),
            "editar_usuario": ("editar_usuario.png", 32, 32),
            "editar_usuario_blanco": ("editar_usuario_blanco.png", 30, 30),  # Versión blanca para título
            "eliminar_usuario": ("eliminar_usuario.png", 32, 32),
            "permisos": ("permisos_usuario.png", 32, 32),
            "permisos_blanco": ("permisos_usuario_blanco.png", 30, 30),  # Versión blanca para título
            
            # Iconos para etiquetas (más pequeños)
            "usuarios": ("usuarios.png", 30, 30),  # Aumenté el tamaño para el título
            "reloj": ("reloj.png", 40, 40)
        }
        
        for nombre_icono, info_icono in mapeo_iconos.items():
            nombre_archivo, ancho, alto = info_icono
            self.iconos[nombre_icono] = cargar_icono(nombre_archivo, ancho, alto)

    def widgets(self):
        """Configura la interfaz gráfica"""
        # Configuración del frame principal
        self.configure(fg_color=COLOR_FONDO_FORMULARIOS, corner_radius=0)
        
        # Frame principal que ocupa todo el espacio
        frame_principal = ctk.CTkFrame(
            self,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=0
        )
        frame_principal.pack(fill="both", expand=True, padx=20, pady=(20,0))

        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(0, 20), padx=30)

        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)

        icono_usuarios = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("usuarios"),
            compound="left"
        )
        icono_usuarios.pack(side="left", padx=(20, 15))

        ctk.CTkLabel(
            contenedor_titulo,
            text="ADMINISTRAR USUARIOS",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        ).pack(side="left")

        # Frame para fecha/hora
        frame_info = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_FONDO_FORMULARIOS,
            height=60
        )
        frame_info.pack(fill="x", padx=0, pady=0)

        # Fecha y hora - Ahora con iconos dinámicos
        frame_fecha_hora = ctk.CTkFrame(frame_info, fg_color=COLOR_TRANSPARENTE)
        frame_fecha_hora.pack(side="right", padx=20, pady=10)

        # Obtener día actual
        dia_actual = datetime.datetime.now().day

        # Frame para fecha
        frame_fecha = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_fecha.pack(side="left", padx=15, anchor="center")

        # Icono de calendario con número del día
        self.icono_calendario = ctk.CTkLabel(
            frame_fecha,
            text="",
            image=cargar_icono(dia_actual, 40, 40)
        )
        self.icono_calendario.pack(pady=(0, 5))

        self.label_fecha = ctk.CTkLabel(
            frame_fecha,
            text=datetime.datetime.now().strftime("%d-%m-%Y"),
            font=FUENTE_FECHA_HORA,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="center"
        )
        self.label_fecha.pack()

        # Frame para hora
        frame_hora = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_hora.pack(side="left", padx=15, anchor="center")

        # Icono de reloj
        icono_reloj = ctk.CTkLabel(
            frame_hora,
            text="",
            image=self.iconos.get("reloj")
        )
        icono_reloj.pack(pady=(0, 5))

        self.label_hora = ctk.CTkLabel(
            frame_hora,
            text="",
            font=FUENTE_FECHA_HORA,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="center"
        )
        self.label_hora.pack()
        
        # Iniciar la actualización de hora/fecha
        actualizar_hora_y_fecha(
            label_hora=self.label_hora,
            label_fecha=self.label_fecha,
            icono_calendario=self.icono_calendario
        )

        # Tabla de usuarios
        frame_tabla = ctk.CTkFrame(frame_principal, fg_color=COLOR_TREVIEW_FONDO)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=("id", "usuario", "rol", "acciones"),
            show="headings"
        )
        
        # Configurar columnas
        self.tabla.heading("id", text="ID")
        self.tabla.heading("usuario", text="Usuario")
        self.tabla.heading("rol", text="Rol de usuario")
        self.tabla.heading("acciones", text="Acciones")
        
        # Ajustar anchos de columna
        self.tabla.column("id", width=50)
        self.tabla.column("usuario", width=200)
        self.tabla.column("rol", width=150)
        self.tabla.column("acciones", width=200)
        
        # Barra de desplazamiento
        barra_desplazamiento = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=barra_desplazamiento.set)
        
        # Colocar tabla y scrollbar
        self.tabla.pack(side="left", fill="both", expand=True)
        barra_desplazamiento.pack(side="right", fill="y")
        
        # Estilo para el Treeview
        estilo = ttk.Style()
        estilo.configure("Treeview", 
                    font=FUENTE_TREVIEW,
                    background=COLOR_TREVIEW_FONDO,
                    foreground=COLOR_TEXTO_OSCURO,
                    fieldbackground=COLOR_TREVIEW_FONDO)
        estilo.configure("Treeview.Heading", 
                    font=FUENTE_TREVIEW_HEADING,
                    background=COLOR_TREVIEW_ENCABEZADO)

        # Frame inferior para botones
        frame_inferior = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_FONDO_FORMULARIOS,
            height=60
        )
        frame_inferior.pack(fill="x", padx=10, pady=10)

        # Botón Agregar Usuario (verde)
        self.boton_agregar = ctk.CTkButton(
            frame_inferior,
            text="Agregar Usuario",
            image=self.iconos.get("agregar_usuario"),
            compound="left",
            width=150,
            height=40,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL,
            command=self.mostrar_agregar_usuario
        )
        self.boton_agregar.pack(side="left", padx=10, pady=10)

        # Botón Actualizar Usuario (azul)
        self.boton_editar = ctk.CTkButton(
            frame_inferior,
            text="Editar Usuario",
            image=self.iconos.get("editar_usuario"),
            compound="left",
            width=150,
            height=40,
            fg_color=COLOR_AZUL,
            hover_color=COLOR_AZUL_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL,
            command=self.editar_usuario_seleccionado
        )
        self.boton_editar.pack(side="left", padx=10, pady=10)

        # Botón Eliminar Usuario (rojo)
        self.boton_eliminar = ctk.CTkButton(
            frame_inferior,
            text="Eliminar Usuario",
            image=self.iconos.get("eliminar_usuario"),
            compound="left",
            width=150,
            height=40,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL,
            command=self.eliminar_usuario_seleccionado
        )
        self.boton_eliminar.pack(side="left", padx=10, pady=10)

        # Botón Gestionar Permisos (amarillo)
        self.boton_permisos = ctk.CTkButton(
            frame_inferior,
            text="Gestionar Permisos",
            image=self.iconos.get("permisos"),
            compound="left",
            width=150,
            height=40,
            fg_color=COLOR_AMARILLO,
            hover_color=COLOR_AMARILLO_HOVER,
            text_color=COLOR_TEXTO_OSCURO,
            corner_radius=8,
            font=FUENTE_NORMAL,
            command=self.gestionar_permisos
        )
        self.boton_permisos.pack(side="left", padx=10, pady=10)
    
    def cargar_usuarios(self):
        """Carga los usuarios desde la base de datos"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
            
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                # Consultar usuarios con sus roles
                query = """
                SELECT u.id, u.username, r.nombre as rol
                FROM usuarios u
                JOIN roles r ON u.id_rol = r.id
                ORDER BY u.id
                """
                
                cursor.execute(query)
                usuarios = cursor.fetchall()
                
                # Insertar en la tabla
                for usuario in usuarios:
                    self.tabla.insert("", "end", values=(
                        usuario['id'],
                        usuario['username'],
                        usuario['rol'],
                        "Editar | Permisos"
                    ))
                    
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar usuarios: {e}")
            finally:
                db.close()
                
    def mostrar_agregar_usuario(self):
        """Muestra el formulario para agregar un nuevo usuario"""
        # Crear ventana emergente
        ventana = ctk.CTkToplevel(self)
        ventana.title("Agregar Usuario")
        ventana.geometry("550x650")
        ventana.resizable(False, False)
        ventana.grab_set()
        
        # Centrar la ventana
        centrar_ventana(ventana)
        
        # Configurar icono de la ventana
        configurar_icono_ventana(ventana)
        
        # Frame principal (todo el fondo)
        frame_principal = ctk.CTkFrame(
            ventana,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=0
        )
        frame_principal.pack(fill="both", expand=True)
        
        # Frame para el título
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(20, 30), padx=60)
        
        # Contenedor para el título con icono
        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)
        
        # Icono de agregar usuario
        icono_agregar = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("agregar_usuario")
        )
        icono_agregar.pack(side="left", padx=(20, 15))
        
        # Título
        ctk.CTkLabel(
            contenedor_titulo,
            text="AGREGAR USUARIO",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        ).pack(side="left")
        
        # Contenedor para el formulario
        contenedor_form = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_TRANSPARENTE
        )
        contenedor_form.pack(fill="both", expand=True, padx=40, pady=(0, 20))
        
        # Nombre de usuario
        frame_usuario = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_usuario.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(
            frame_usuario,
            text="Nombre de Usuario:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        entrada_username = ctk.CTkEntry(
            frame_usuario,
            width=460,
            height=40,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            border_width=2
        )
        entrada_username.pack()
        
        # Contraseña
        frame_password = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_password.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(
            frame_password,
            text="Contraseña:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        # Frame para contraseña y botón mostrar
        frame_input_pass = ctk.CTkFrame(frame_password, fg_color=COLOR_TRANSPARENTE)
        frame_input_pass.pack(fill="x")
        
        entrada_password = ctk.CTkEntry(
            frame_input_pass,
            width=410,
            height=40,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            show="*",
            border_color=COLOR_BORDE,
            border_width=2
        )
        entrada_password.pack(side="left")
        
        # Botón para mostrar/ocultar contraseña
        boton_mostrar_pass = ctk.CTkButton(
            frame_input_pass,
            text="",
            width=40,
            height=40,
            image=cargar_icono("mostrar_password.png", 20, 20),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            command=lambda: entrada_password.configure(show="" if entrada_password.cget('show') == "*" else "*")
        )
        boton_mostrar_pass.pack(side="left", padx=(10, 0))
        
        # Confirmar contraseña
        frame_confirm = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_confirm.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(
            frame_confirm,
            text="Confirmar Contraseña:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        # Frame para confirmar contraseña y botón mostrar
        frame_input_confirm = ctk.CTkFrame(frame_confirm, fg_color=COLOR_TRANSPARENTE)
        frame_input_confirm.pack(fill="x")
        
        entrada_confirm = ctk.CTkEntry(
            frame_input_confirm,
            width=410,
            height=40,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            show="*",
            border_color=COLOR_BORDE,
            border_width=2
        )
        entrada_confirm.pack(side="left")
        
        # Botón para mostrar/ocultar confirmar contraseña
        boton_mostrar_confirm = ctk.CTkButton(
            frame_input_confirm,
            text="",
            width=40,
            height=40,
            image=cargar_icono("mostrar_password.png", 20, 20),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            command=lambda: entrada_confirm.configure(show="" if entrada_confirm.cget('show') == "*" else "*")
        )
        boton_mostrar_confirm.pack(side="left", padx=(10, 0))
        
        # Rol
        frame_rol = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_rol.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(
            frame_rol,
            text="Rol:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        # Obtener roles disponibles (excluyendo Administrador)
        roles = self.obtener_roles_no_admin()
        
        combo_rol = ctk.CTkComboBox(
            frame_rol,
            width=460,
            height=40,
            font=FUENTE_NORMAL,
            values=roles,
            state="readonly",
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            button_color=COLOR_AZUL_CLARO,
            button_hover_color=COLOR_AZUL_CLARO_HOVER
        )
        combo_rol.pack()
        
        # Botones de acción
        frame_botones = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_botones.pack(fill="x", pady=(30, 20))
        
        # Botón Cancelar
        boton_cancelar = ctk.CTkButton(
            frame_botones,
            text="Cancelar",
            font=FUENTE_NORMAL_BOLD,
            width=150,
            height=40,
            fg_color=COLOR_ROJO,
            text_color=COLOR_TEXTO_CLARO,
            hover_color=COLOR_ROJO_HOVER,
            corner_radius=8,
            command=ventana.destroy
        )
        boton_cancelar.pack(side="left", padx=10)
        
        # Botón Guardar
        boton_guardar = ctk.CTkButton(
            frame_botones,
            text="Guardar",
            font=FUENTE_NORMAL_BOLD,
            width=150,
            height=40,
            fg_color=COLOR_VERDE,
            text_color=COLOR_TEXTO_CLARO,
            hover_color=COLOR_VERDE_HOVER,
            corner_radius=8,
            command=lambda: self.guardar_nuevo_usuario(
                ventana,
                entrada_username.get(),
                entrada_password.get(),
                entrada_confirm.get(),
                combo_rol.get()
            )
        )
        boton_guardar.pack(side="right", padx=10)
        
        # Configurar validación en tiempo real
        entrada_username.bind("<KeyRelease>", lambda e: self.validar_entrada_usuario(entrada_username))
        entrada_password.bind("<KeyRelease>", lambda e: self.validar_entrada_password(entrada_password))
        entrada_confirm.bind("<KeyRelease>", lambda e: self.validar_entrada_confirm(entrada_confirm, entrada_password))
        
        # Establecer foco inicial
        entrada_username.focus_set()

    def validar_entrada_confirm(self, entrada_confirm, entrada_password):
        """Valida que la confirmación de contraseña coincida con la contraseña"""
        if entrada_confirm.get() != entrada_password.get():
            entrada_confirm.configure(border_color=COLOR_ERROR)
        else:
            entrada_confirm.configure(border_color=COLOR_BORDE)

    def validar_formato_usuario(self, username):
        """Valida que el nombre de usuario cumpla con los requisitos"""
        if len(username) < LONGITUD_MIN_USER or len(username) > LONGITUD_MAX_USER:
            return False
        
        if not all(c in CARACTERES_PERMITIDOS_USER for c in username):
            return False
        
        if username.startswith(('.', '-', '_')) or username.endswith(('.', '-', '_')):
            return False
        
        if '..' in username or '--' in username or '__' in username:
            return False
        
        return True

    def guardar_nuevo_usuario(self, ventana, username, password, confirm, rol):
        """Guarda un nuevo usuario en la base de datos"""
        # Validar campos requeridos
        if not username or not password or not confirm or not rol:
            messagebox.showerror("Error", "Todos los campos son requeridos")
            return

        # Validar que las contraseñas coincidan
        if password != confirm:
            messagebox.showerror("Error", "Las contraseñas no coinciden")
            return

        # Validar formato de usuario y contraseña
        if not self.validar_formato_usuario(username):
            messagebox.showerror(
                "Error", 
                f"Nombre de usuario inválido.\n"
                f"Debe tener entre {LONGITUD_MIN_USER} y {LONGITUD_MAX_USER} caracteres.\n"
                f"Solo se permiten letras, números, guiones (-), guiones bajos (_) y puntos (.)."
            )
            return

        if not self.validar_formato_password(password):
            messagebox.showerror(
                "Error",
                f"Contraseña inválida.\n"
                f"Debe tener entre {LONGITUD_MIN_PASS} y {LONGITUD_MAX_PASS} caracteres.\n"
                f"Debe contener al menos una mayúscula, una minúscula y un número."
            )
            return

        # Verificar si el usuario ya existe
        if self.verificar_usuario_existente(username):
            messagebox.showerror("Error", "El nombre de usuario ya existe")
            return

        # Obtener ID del rol seleccionado
        db = Database()
        conexion = db.connect()
        if not conexion:
            messagebox.showerror("Error", "No se pudo conectar a la base de datos")
            return

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute("SELECT id FROM roles WHERE nombre = %s", (rol,))
            rol_data = cursor.fetchone()
            
            if not rol_data:
                messagebox.showerror("Error", "Rol no encontrado")
                return

            # Hashear la contraseña
            hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
            
            # Insertar el nuevo usuario
            cursor.execute(
                "INSERT INTO usuarios (username, password, id_rol) VALUES (%s, %s, %s)",
                (username, hashed_password, rol_data['id'])
            )
            
            # Obtener el ID del usuario recién creado
            usuario_id = cursor.lastrowid
            
            # Si el rol tiene permisos, asignarlos al usuario
            cursor.execute(
                "SELECT p.id FROM permisos p "
                "JOIN permisos_rol pr ON p.id = pr.id_permiso "
                "WHERE pr.id_rol = %s",
                (rol_data['id'],)
            )
            
            permisos = cursor.fetchall()
            for permiso in permisos:
                cursor.execute(
                    "INSERT INTO permisos_usuario (id_usuario, id_permiso) VALUES (%s, %s)",
                    (usuario_id, permiso['id'])
                )
            
            conexion.commit()
            messagebox.showinfo("Éxito", "Usuario creado exitosamente")
            ventana.destroy()
            self.cargar_usuarios()  # Actualizar la tabla
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al crear usuario: {str(e)}")
            if conexion:
                conexion.rollback()
        finally:
            if conexion:
                db.close()

    def editar_usuario_seleccionado(self):
        """Edita el usuario seleccionado en la tabla"""
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor seleccione un usuario para editar")
            return
            
        # Obtener datos del usuario seleccionado
        item = self.tabla.item(seleccion[0])
        id_usuario = item['values'][0]
        username = item['values'][1]
        rol_actual = item['values'][2]
        
        # Evitar editar el usuario Admin si el usuario actual no es Admin
        if username.lower() == 'admin' and self.controller.get_current_username().lower() != 'admin':
            messagebox.showerror("Error", "No tiene permisos para editar el usuario administrador")
            return
            
        # Crear ventana emergente
        ventana = ctk.CTkToplevel(self)
        ventana.title("Editar Usuario")
        ventana.geometry("550x650")  # Aumentamos el tamaño para acomodar los nuevos campos
        ventana.resizable(False, False)
        ventana.grab_set()
        
        # Configurar icono de la ventana
        configurar_icono_ventana(ventana)
        
        # Frame principal (todo el fondo)
        frame_principal = ctk.CTkFrame(
            ventana,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=0
        )
        frame_principal.pack(fill="both", expand=True)
        
        # Frame para el título
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(20, 30), padx=60)
        
        # Contenedor para el título con icono
        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)
        
        # Icono de editar usuario blanco
        icono_editar = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("editar_usuario_blanco")
        )
        icono_editar.pack(side="left", padx=(20, 15))
        
        # Título
        ctk.CTkLabel(
            contenedor_titulo,
            text="EDITAR USUARIO",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        ).pack(side="left")
        
        # Contenedor para el formulario
        contenedor_form = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_TRANSPARENTE
        )
        contenedor_form.pack(fill="both", expand=True, padx=40, pady=(0, 20))
        
        # Nombre de usuario
        ctk.CTkLabel(
            contenedor_form,
            text="Nombre de Usuario:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        entrada_username = ctk.CTkEntry(
            contenedor_form,
            width=460,
            height=40,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            border_width=2
        )
        entrada_username.pack(pady=(0, 15))
        entrada_username.insert(0, username)
        
        # Ahora el usuario Admin siempre se puede editar si estamos logueados como admin
        
        # Variables para controlar la visibilidad de contraseñas
        mostrar_pass_actual = ctk.BooleanVar(value=False)
        mostrar_pass_nueva = ctk.BooleanVar(value=False)
        mostrar_pass_confirm = ctk.BooleanVar(value=False)
        
        # Contraseña actual (solo se pide para usuarios existentes)
        frame_pass_actual = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_pass_actual.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(
            frame_pass_actual,
            text="Contraseña Actual (requerida para cambiar contraseña):",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        # Frame para contraseña actual y botón mostrar
        frame_input_pass_actual = ctk.CTkFrame(frame_pass_actual, fg_color=COLOR_TRANSPARENTE)
        frame_input_pass_actual.pack(fill="x")
        
        entrada_password_actual = ctk.CTkEntry(
            frame_input_pass_actual,
            width=410,
            height=40,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            show="*",
            border_color=COLOR_BORDE,
            border_width=2
        )
        entrada_password_actual.pack(side="left")
        
        # Función para alternar visibilidad de contraseña actual
        def toggle_password_actual():
            if mostrar_pass_actual.get():
                entrada_password_actual.configure(show="")
                boton_mostrar_pass_actual.configure(
                    image=cargar_icono("ocultar_password.png", 20, 20)
                )
            else:
                entrada_password_actual.configure(show="*")
                boton_mostrar_pass_actual.configure(
                    image=cargar_icono("mostrar_password.png", 20, 20)
                )
            mostrar_pass_actual.set(not mostrar_pass_actual.get())
        
        # Botón para mostrar/ocultar contraseña actual
        boton_mostrar_pass_actual = ctk.CTkButton(
            frame_input_pass_actual,
            text="",
            width=40,
            height=40,
            image=cargar_icono("mostrar_password.png", 20, 20),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            command=toggle_password_actual
        )
        boton_mostrar_pass_actual.pack(side="left", padx=(10, 0))
        
        # Nueva Contraseña
        frame_pass_nueva = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_pass_nueva.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(
            frame_pass_nueva,
            text="Nueva Contraseña:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        # Frame para nueva contraseña y botón mostrar
        frame_input_pass_nueva = ctk.CTkFrame(frame_pass_nueva, fg_color=COLOR_TRANSPARENTE)
        frame_input_pass_nueva.pack(fill="x")
        
        entrada_password_nueva = ctk.CTkEntry(
            frame_input_pass_nueva,
            width=410,
            height=40,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            placeholder_text="Dejar vacío para no cambiar",
            show="*",
            border_color=COLOR_BORDE,
            border_width=2
        )
        entrada_password_nueva.pack(side="left")
        
        # Función para alternar visibilidad de nueva contraseña
        def toggle_password_nueva():
            if mostrar_pass_nueva.get():
                entrada_password_nueva.configure(show="")
                boton_mostrar_pass_nueva.configure(
                    image=cargar_icono("ocultar_password.png", 20, 20)
                )
            else:
                entrada_password_nueva.configure(show="*")
                boton_mostrar_pass_nueva.configure(
                    image=cargar_icono("mostrar_password.png", 20, 20)
                )
            mostrar_pass_nueva.set(not mostrar_pass_nueva.get())
        
        # Botón para mostrar/ocultar nueva contraseña
        boton_mostrar_pass_nueva = ctk.CTkButton(
            frame_input_pass_nueva,
            text="",
            width=40,
            height=40,
            image=cargar_icono("mostrar_password.png", 20, 20),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            command=toggle_password_nueva
        )
        boton_mostrar_pass_nueva.pack(side="left", padx=(10, 0))
        
        # Confirmar Nueva Contraseña
        frame_pass_confirm = ctk.CTkFrame(contenedor_form, fg_color=COLOR_TRANSPARENTE)
        frame_pass_confirm.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(
            frame_pass_confirm,
            text="Confirmar Nueva Contraseña:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        # Frame para confirmar contraseña y botón mostrar
        frame_input_pass_confirm = ctk.CTkFrame(frame_pass_confirm, fg_color=COLOR_TRANSPARENTE)
        frame_input_pass_confirm.pack(fill="x")
        
        entrada_password_confirm = ctk.CTkEntry(
            frame_input_pass_confirm,
            width=410,
            height=40,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            placeholder_text="Confirmar nueva contraseña",
            show="*",
            border_color=COLOR_BORDE,
            border_width=2
        )
        entrada_password_confirm.pack(side="left")
        
        # Función para alternar visibilidad de confirmar contraseña
        def toggle_password_confirm():
            if mostrar_pass_confirm.get():
                entrada_password_confirm.configure(show="")
                boton_mostrar_pass_confirm.configure(
                    image=cargar_icono("ocultar_password.png", 20, 20)
                )
            else:
                entrada_password_confirm.configure(show="*")
                boton_mostrar_pass_confirm.configure(
                    image=cargar_icono("mostrar_password.png", 20, 20)
                )
            mostrar_pass_confirm.set(not mostrar_pass_confirm.get())
        
        # Botón para mostrar/ocultar confirmar contraseña
        boton_mostrar_pass_confirm = ctk.CTkButton(
            frame_input_pass_confirm,
            text="",
            width=40,
            height=40,
            image=cargar_icono("mostrar_password.png", 20, 20),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            command=toggle_password_confirm
        )
        boton_mostrar_pass_confirm.pack(side="left", padx=(10, 0))
        
        # Rol
        ctk.CTkLabel(
            contenedor_form,
            text="Rol:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="w"
        ).pack(anchor="w", pady=(0, 5))
        
        # Obtener roles disponibles (excluyendo Administrador)
        roles = self.obtener_roles_no_admin()
        
        # Si el rol actual es Administrador, mantenerlo en la lista
        if rol_actual == 'Administrador':
            roles = [rol_actual] + roles if 'Administrador' not in roles else roles
        
        # Configurar ComboBox y asegurar que admin siempre tenga rol Administrador
        combo_rol = ctk.CTkComboBox(
            contenedor_form,
            width=460,
            height=40,
            font=FUENTE_NORMAL,
            values=roles,
            state="readonly" if username.lower() != 'admin' else "disabled",
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            button_color=COLOR_AZUL_CLARO,
            button_hover_color=COLOR_AZUL_CLARO_HOVER
        )
        combo_rol.pack(pady=(0, 20))
        
        # Establecer el valor, asegurando que admin tenga siempre rol Administrador
        if username.lower() == 'admin':
            combo_rol.set('Administrador')
        else:
            combo_rol.set(rol_actual)
        
        # Frame para botones
        frame_botones = ctk.CTkFrame(frame_principal, fg_color=COLOR_TRANSPARENTE)
        frame_botones.pack(pady=(5, 30))
        
        # Botón de guardar
        def guardar_cambios():
            nuevo_username = entrada_username.get().strip()
            pass_actual = entrada_password_actual.get().strip()
            pass_nueva = entrada_password_nueva.get().strip()
            pass_confirm = entrada_password_confirm.get().strip()
            
            # Asegurarse que el usuario Admin siempre tenga el rol Administrador
            if username.lower() == 'admin':
                nuevo_rol = 'Administrador'  # Forzar rol Administrador para admin
            else:
                nuevo_rol = combo_rol.get()
            
            # Validaciones
            if not nuevo_username:
                messagebox.showerror("Error", "El nombre de usuario no puede estar vacío")
                return
                
            if nuevo_username != username:
                # Verificar que el nuevo nombre no exista
                if self.verificar_usuario_existente(nuevo_username, excluir_id=id_usuario):
                    messagebox.showerror("Error", "El nombre de usuario ya existe")
                    return
            
            # Validar cambio de contraseña
            nueva_pass = None
            if pass_nueva or pass_confirm:
                # Si se intentó cambiar la contraseña
                if not pass_actual:
                    messagebox.showerror("Error", "Debe ingresar la contraseña actual para cambiar la contraseña")
                    return
                
                # Verificar contraseña actual
                if not self.verificar_password_actual(id_usuario, pass_actual):
                    messagebox.showerror("Error", "La contraseña actual no es correcta")
                    return
                
                # Verificar que las contraseñas nuevas coincidan
                if pass_nueva != pass_confirm:
                    messagebox.showerror("Error", "Las nuevas contraseñas no coinciden")
                    return
                
                # Validar formato de nueva contraseña
                if username.lower() != 'admin':  # Para usuarios normales, validar más restricciones
                    if not self.validar_formato_password(pass_nueva):
                        messagebox.showerror(
                            "Error", 
                            f"La contraseña debe tener entre {LONGITUD_MIN_PASS} y {LONGITUD_MAX_PASS} caracteres, "
                            "incluyendo mayúsculas, minúsculas y números"
                        )
                        return
                else:  # Para admin, solo validar longitud
                    if len(pass_nueva) < LONGITUD_MIN_PASS or len(pass_nueva) > LONGITUD_MAX_PASS:
                        messagebox.showerror(
                            "Error", 
                            f"La contraseña debe tener entre {LONGITUD_MIN_PASS} y {LONGITUD_MAX_PASS} caracteres"
                        )
                        return
                
                nueva_pass = pass_nueva
            
            # Actualizar en la base de datos
            try:
                self.actualizar_usuario(id_usuario, nuevo_username, nueva_pass, nuevo_rol)
                ventana.destroy()
                self.cargar_usuarios()
            except Exception as e:
                messagebox.showerror("Error", f"Error al actualizar usuario: {str(e)}")
        
        ctk.CTkButton(
            frame_botones,
            text="Guardar Cambios",
            font=FUENTE_NORMAL_BOLD,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            width=170,
            height=45,
            command=guardar_cambios
        ).pack(side="left", padx=(0, 10))
        
        # Botón de cancelar
        ctk.CTkButton(
            frame_botones,
            text="Cancelar",
            font=FUENTE_NORMAL_BOLD,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            width=150,
            height=45,
            command=ventana.destroy
        ).pack(side="left")
        
        # Centrar la ventana después de que todos los widgets estén configurados
        ventana.after(100, lambda: centrar_ventana(ventana))
    
    def eliminar_usuario_seleccionado(self):
        """Elimina el usuario seleccionado en la tabla"""
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor seleccione un usuario para eliminar")
            return
            
        # Obtener datos del usuario seleccionado
        item = self.tabla.item(seleccion[0])
        id_usuario = item['values'][0]
        username = item['values'][1]
        
        # No permitir eliminar el usuario Admin
        if username.lower() == 'admin':
            messagebox.showerror("Error", "No se puede eliminar el usuario administrador")
            return
        
        # Confirmar eliminación
        confirmacion = messagebox.askyesno(
            "Confirmar eliminación", 
            f"¿Está seguro de eliminar al usuario {username}?"
        )
        
        if confirmacion:
            db = Database()
            conexion = db.connect()
            
            if conexion:
                try:
                    cursor = conexion.cursor()
                    
                    # Eliminar usuario
                    cursor.execute("DELETE FROM usuarios WHERE id = %s", (id_usuario,))
                    conexion.commit()
                    
                    messagebox.showinfo("Éxito", "Usuario eliminado correctamente")
                    self.cargar_usuarios()
                    
                except Exception as e:
                    messagebox.showerror("Error", f"Error al eliminar usuario: {e}")
                finally:
                    db.close()
    
    def gestionar_permisos(self):
        """Gestiona los permisos del usuario seleccionado"""
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", "Por favor seleccione un usuario para gestionar permisos")
            return
            
        # Obtener datos del usuario seleccionado
        item = self.tabla.item(seleccion[0])
        id_usuario = item['values'][0]
        username = item['values'][1]
        rol_actual = item['values'][2]
        
        # Evitar editar permisos del usuario Admin
        if username.lower() == 'admin':
            messagebox.showerror("Error", "No se pueden modificar los permisos del administrador")
            return
            
        # Crear ventana emergente
        ventana = ctk.CTkToplevel(self)
        ventana.title("Gestionar Permisos")
        ventana.geometry("600x650")
        ventana.resizable(False, False)
        ventana.grab_set()
        
        # Configurar icono de la ventana
        configurar_icono_ventana(ventana)
        
        # Frame principal (todo el fondo)
        frame_principal = ctk.CTkFrame(
            ventana,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=0
        )
        frame_principal.pack(fill="both", expand=True)
        
        # Frame para el título
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(20, 30), padx=60)
        
        # Contenedor para el título con icono
        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)
        
        # Icono de permisos usuario blanco
        icono_permisos = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("permisos_blanco")
        )
        icono_permisos.pack(side="left", padx=(20, 15))
        
        # Título
        ctk.CTkLabel(
            contenedor_titulo,
            text="GESTIONAR PERMISOS",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        ).pack(side="left")
        
        # Marco de información
        marco_info = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_CLARO,
            corner_radius=8
        )
        marco_info.pack(fill="x", padx=30, pady=(0, 20))
        
        # Contenedor de información
        contenedor_info = ctk.CTkFrame(marco_info, fg_color=COLOR_TRANSPARENTE)
        contenedor_info.pack(fill="x", padx=20, pady=15)
        
        # Información de usuario y rol
        ctk.CTkLabel(
            contenedor_info,
            text=f"Usuario: {username}",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_CLARO
        ).pack(side="left", padx=(0, 20))
        
        ctk.CTkLabel(
            contenedor_info,
            text=f"Rol: {rol_actual}",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_CLARO
        ).pack(side="left")
        
        # Contenedor de permisos
        contenedor_permisos = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            border_width=1,
            border_color=COLOR_BORDE
        )
        contenedor_permisos.pack(fill="both", expand=True, padx=30, pady=(0, 20))
        
        # Etiqueta para permisos
        ctk.CTkLabel(
            contenedor_permisos,
            text="Permisos individuales para este usuario:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        ).pack(anchor="w", padx=20, pady=(15, 5))
        
        # Etiqueta de información
        ctk.CTkLabel(
            contenedor_permisos,
            text="Los permisos seleccionados se aplicarán solo a este usuario.",
            font=FUENTE_NORMAL,
            text_color=COLOR_TEXTO_OSCURO
        ).pack(anchor="w", padx=20, pady=(0, 10))
        
        # Frame para checkboxes
        frame_checks = ctk.CTkScrollableFrame(
            contenedor_permisos,
            fg_color=COLOR_TEXTO_CLARO,
            width=470,
            height=250
        )
        frame_checks.pack(padx=20, pady=(0, 15), fill="both", expand=True)
        
        # Definir los módulos en el orden específico según container.py
        db = Database()
        conexion = db.connect()
        modulos_disponibles = []
        
        # Orden específico de módulos según lo solicitado
        orden_modulos = ['ventas', 'inventario', 'clientes', 'proveedor', 'pedidos', 'gastos', 'estadisticas', 'usuarios', 'configuracion']
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                # Obtener todos los módulos pero los ordenaremos manualmente después
                cursor.execute("SELECT id, modulo FROM permisos")
                todos_modulos = cursor.fetchall()
                
                # Ordenar los módulos según el orden especificado
                modulos_dict = {m['modulo']: m for m in todos_modulos}
                modulos_disponibles = [modulos_dict[modulo] for modulo in orden_modulos if modulo in modulos_dict]
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar módulos: {e}")
            finally:
                db.close()
        
        # Obtener permisos actuales del usuario
        permisos_actuales = db.obtener_permisos_usuario(id_usuario)
        
        # Obtener permisos del rol para mostrarlos como referencia
        permisos_rol = []
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                query = """
                SELECT p.modulo 
                FROM permisos p 
                JOIN permisos_rol pr ON p.id = pr.id_permiso 
                JOIN roles r ON pr.id_rol = r.id 
                WHERE r.nombre = %s
                """
                cursor.execute(query, (rol_actual,))
                permisos_rol = [row['modulo'] for row in cursor.fetchall()]
            except Exception as e:
                print(f"Error al obtener permisos del rol: {e}")
            finally:
                db.close()
        
        # Variables para checkboxes
        checkboxes_vars = {}
        
        # Crear checkboxes para cada módulo
        for modulo in modulos_disponibles:
            # Asegurar que se muestre el nombre correcto para cada módulo
            nombre_modulo = modulo['modulo']
            # Capitalizar el nombre del módulo para mostrarlo en la interfaz
            nombre_modulo = nombre_modulo.capitalize()
            # Verificar si el módulo está en los permisos actuales del usuario
            tiene_permiso = modulo['modulo'] in permisos_actuales
            # Verificar si el módulo está en los permisos del rol
            es_permiso_rol = modulo['modulo'] in permisos_rol
            
            # Crear frame para cada módulo
            frame_modulo = ctk.CTkFrame(
                frame_checks,
                fg_color=COLOR_TRANSPARENTE
            )
            frame_modulo.pack(fill="x", pady=5)
            
            # Variable para el checkbox
            var = ctk.StringVar(value="1" if tiene_permiso else "0")
            checkboxes_vars[modulo['modulo']] = var
            
            # Checkbox para el módulo
            checkbox = ctk.CTkCheckBox(
                frame_modulo,
                text=nombre_modulo,
                font=FUENTE_NORMAL,
                text_color=COLOR_TEXTO_OSCURO,
                variable=var,
                onvalue="1",
                offvalue="0",
                checkbox_width=24,
                checkbox_height=24,
                corner_radius=5,
                fg_color=COLOR_AZUL_CLARO
            )
            checkbox.pack(side="left")
            
            # Indicador si es parte del rol
            if es_permiso_rol:
                ctk.CTkLabel(
                    frame_modulo,
                    text="(Incluido en rol)",
                    font=("Arial", 10),
                    text_color=COLOR_AZUL_OSCURO
                ).pack(side="left", padx=(10, 0))
        
        # Frame para botones
        frame_botones = ctk.CTkFrame(frame_principal, fg_color=COLOR_TRANSPARENTE)
        frame_botones.pack(pady=(0, 20))
        
        # Botón de guardar
        def guardar_permisos():
            # Obtener los permisos seleccionados
            nuevos_permisos = [
                modulo for modulo, var in checkboxes_vars.items() 
                if var.get() == "1"
            ]
            
            # Actualizar permisos en la base de datos
            if db.actualizar_permisos_usuario(id_usuario, nuevos_permisos):
                messagebox.showinfo("Éxito", "Permisos actualizados correctamente")
                ventana.destroy()
            else:
                messagebox.showerror("Error", "No se pudieron actualizar los permisos")
        
        ctk.CTkButton(
            frame_botones,
            text="Guardar Permisos",
            font=FUENTE_NORMAL_BOLD,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            width=200,
            height=45,
            command=guardar_permisos
        ).pack(side="left", padx=10)
        
        # Botón de cancelar
        ctk.CTkButton(
            frame_botones,
            text="Cancelar",
            font=FUENTE_NORMAL_BOLD,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            width=150,
            height=45,
            command=ventana.destroy
        ).pack(side="left", padx=10)
        
        # Centrar la ventana después de que todos los widgets estén configurados
        ventana.after(100, lambda: centrar_ventana(ventana))
    
    def obtener_roles(self):
        """Obtiene lista de roles desde la base de datos"""
        roles = []
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                cursor.execute("SELECT nombre FROM roles ORDER BY id")
                
                for rol in cursor.fetchall():
                    roles.append(rol['nombre'])
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al obtener roles: {e}")
            finally:
                db.close()
                
        return roles
    
    def obtener_roles_no_admin(self):
        """Obtiene lista de roles desde la base de datos, excluyendo el rol Administrador"""
        roles = []
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                # Excluir Administrador de la lista de roles
                cursor.execute("SELECT nombre FROM roles WHERE nombre != 'Administrador' ORDER BY id")
                
                for rol in cursor.fetchall():
                    roles.append(rol['nombre'])
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al obtener roles: {e}")
            finally:
                db.close()
                
        return roles
    
    def verificar_usuario_existente(self, username, excluir_id=None):
        """Verifica si un nombre de usuario ya existe"""
        db = Database()
        conexion = db.connect()
        existe = False
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                if excluir_id:
                    cursor.execute(
                        "SELECT id FROM usuarios WHERE username = %s AND id != %s", 
                        (username, excluir_id)
                    )
                else:
                    cursor.execute("SELECT id FROM usuarios WHERE username = %s", (username,))
                
                existe = cursor.fetchone() is not None
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al verificar usuario: {e}")
            finally:
                db.close()
                
        return existe
    
    def actualizar_usuario(self, id_usuario, nuevo_username, nueva_pass, nuevo_rol):
        """Actualiza los datos de un usuario en la base de datos"""
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                # Obtener el ID del rol con manejo de posible None
                cursor.execute("SELECT id FROM roles WHERE nombre = %s", (nuevo_rol,))
                rol_data = cursor.fetchone()
                if not rol_data:
                    raise Exception(f"Rol '{nuevo_rol}' no encontrado en la base de datos")
                rol_id = rol_data['id']
                
                # Obtener datos actuales del usuario
                cursor.execute("SELECT username FROM usuarios WHERE id = %s", (id_usuario,))
                usuario_actual = cursor.fetchone()
                
                # Verificar si es el usuario admin antes de actualizar
                es_admin = usuario_actual and usuario_actual['username'].lower() == 'admin'
                
                # Si es admin, asegurarse que siga con rol administrador
                if es_admin:
                    # Verificar y obtener ID del rol administrador
                    cursor.execute("SELECT id FROM roles WHERE nombre = 'Administrador'")
                    admin_rol_data = cursor.fetchone()
                    if not admin_rol_data:
                        raise Exception("Rol 'Administrador' no encontrado en la base de datos")
                    rol_id = admin_rol_data['id']
                
                # Verificar si el usuario que se está actualizando es el usuario actual
                es_usuario_actual = (self.controller.get_current_username().lower() == usuario_actual['username'].lower())
                
                # Actualizar usuario
                if nueva_pass:
                    # Hashear nueva contraseña
                    hashed = bcrypt.hashpw(nueva_pass.encode('utf-8'), bcrypt.gensalt())
                    hashed_str = hashed.decode('utf-8')
                    
                    cursor.execute(
                        "UPDATE usuarios SET username = %s, password = %s, id_rol = %s WHERE id = %s",
                        (nuevo_username, hashed_str, rol_id, id_usuario)
                    )
                else:
                    # Sin cambiar contraseña
                    cursor.execute(
                        "UPDATE usuarios SET username = %s, id_rol = %s WHERE id = %s",
                        (nuevo_username, rol_id, id_usuario)
                    )
                
                conexion.commit()
                messagebox.showinfo("Éxito", "Usuario actualizado correctamente")
                
                # Si se actualiza el usuario que está actualmente logueado,
                # actualizar su nombre en el controlador y en todas las ventanas
                if es_usuario_actual:
                    # Actualizar en el Manager
                    self.controller.usuario_actual['username'] = nuevo_username
                    
                    # Actualizar en todas las ventanas
                    self.actualizar_nombre_usuario_en_ventanas(nuevo_username)
                
            except Exception as e:
                conexion.rollback()
                raise Exception(f"Error al actualizar usuario: {e}")
            finally:
                db.close()
                
    def actualizar_nombre_usuario_en_ventanas(self, nuevo_username):
        """Actualiza el nombre de usuario en todas las ventanas abiertas"""
        # Obtener el contenedor principal (Container)
        container_frame = self.controller.frames.get("Container")
        if not container_frame:
            return
            
        # Actualizar el nombre en la ventana actual si tiene label_usuario
        if hasattr(container_frame, 'current_frame') and container_frame.current_frame:
            if hasattr(container_frame.current_frame, 'label_usuario'):
                container_frame.current_frame.label_usuario.configure(text=nuevo_username)
                
        # Recorrer todas las ventanas almacenadas en el Manager 
        # que podrían tener una referencia al nombre de usuario
        for frame_name, frame in self.controller.frames.items():
            if hasattr(frame, 'label_usuario'):
                frame.label_usuario.configure(text=nuevo_username)
    
    def obtener_permisos_rol(self, nombre_rol):
        """Obtiene los permisos actuales de un rol"""
        permisos = []
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                query = """
                SELECT p.modulo
                FROM permisos p
                JOIN permisos_rol pr ON p.id = pr.id_permiso
                JOIN roles r ON pr.id_rol = r.id
                WHERE r.nombre = %s
                """
                
                cursor.execute(query, (nombre_rol,))
                
                for permiso in cursor.fetchall():
                    permisos.append(permiso['modulo'])
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al obtener permisos: {e}")
            finally:
                db.close()
                
        return permisos
    
    def obtener_todos_los_modulos(self):
        """Obtiene todos los módulos disponibles en el sistema"""
        modulos = []
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                cursor.execute("SELECT modulo FROM permisos ORDER BY id")
                
                for modulo in cursor.fetchall():
                    modulos.append(modulo['modulo'])
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al obtener módulos: {e}")
            finally:
                db.close()
                
        return modulos
    
    def actualizar_permisos_rol(self, nombre_rol, nuevos_permisos):
        """Actualiza los permisos de un rol"""
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                # Obtener ID del rol con manejo de posible None
                cursor.execute("SELECT id FROM roles WHERE nombre = %s", (nombre_rol,))
                rol_data = cursor.fetchone()
                if not rol_data:
                    raise Exception(f"Rol '{nombre_rol}' no encontrado en la base de datos")
                rol_id = rol_data['id']
                
                # Eliminar permisos actuales
                cursor.execute("DELETE FROM permisos_rol WHERE id_rol = %s", (rol_id,))
                
                # Insertar nuevos permisos
                for modulo in nuevos_permisos:
                    # Obtener ID del permiso con manejo de posible None
                    cursor.execute("SELECT id FROM permisos WHERE modulo = %s", (modulo,))
                    permiso_data = cursor.fetchone()
                    if not permiso_data:
                        raise Exception(f"Permiso '{modulo}' no encontrado en la base de datos")
                    permiso_id = permiso_data['id']
                    
                    # Insertar en permisos_rol
                    cursor.execute(
                        "INSERT INTO permisos_rol (id_rol, id_permiso) VALUES (%s, %s)",
                        (rol_id, permiso_id)
                    )
                
                conexion.commit()
                messagebox.showinfo("Éxito", f"Permisos del rol {nombre_rol} actualizados correctamente")
                
            except Exception as e:
                conexion.rollback()
                raise Exception(f"Error al actualizar permisos: {e}")
            finally:
                db.close()
    
    def verificar_password_actual(self, id_usuario, password):
        """Verifica si la contraseña proporcionada coincide con la almacenada para el usuario"""
        db = Database()
        conexion = db.connect()
        
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                # Obtener la contraseña actual del usuario
                cursor.execute("SELECT password FROM usuarios WHERE id = %s", (id_usuario,))
                resultado = cursor.fetchone()
                
                if resultado:
                    # Verificar la contraseña
                    hashed_password = resultado['password'].encode('utf-8')
                    return bcrypt.checkpw(password.encode('utf-8'), hashed_password)
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al verificar contraseña: {e}")
            finally:
                db.close()
                
        return False
    
    def validar_formato_password(self, password):
        """Valida que la contraseña cumpla con los requisitos básicos"""
        if len(password) < LONGITUD_MIN_PASS or len(password) > LONGITUD_MAX_PASS:
            return False
        
        # Validar complejidad
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        
        return has_upper and has_lower and has_digit