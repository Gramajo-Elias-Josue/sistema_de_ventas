import customtkinter as ctk
import bcrypt
from tkinter import messagebox
from config import *
from database import Database
from utils import cargar_icono

class Registro(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.iconos = self.cargar_iconos()
        self.roles_disponibles = self.obtener_roles_db()
        self.widgets()
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    def cargar_iconos(self):
        """Carga todos los iconos necesarios"""
        return {
            'mostrar_password': cargar_icono("mostrar_password.png", 20, 20),
            'ocultar_password': cargar_icono("ocultar_password.png", 20, 20),
            'usuario': cargar_icono("usuarios.png", 20, 20),
            'rol': cargar_icono("rol_usuario.png", 25, 25),
            'logo': cargar_icono("logo.png", 150, 150, "img")
        }

    def obtener_roles_db(self):
        """Obtiene los roles disponibles desde la base de datos (excluyendo Administrador)"""
        db = Database()
        conexion = db.connect()
        roles = []
        
        if conexion:
            try:
                # Verificar y crear roles básicos si no existen
                cursor = conexion.cursor(dictionary=True)
                
                # Roles que deben existir
                roles_necesarios = ['Vendedor', 'Supervisor']
                for rol in roles_necesarios:
                    cursor.execute("SELECT id FROM roles WHERE nombre = %s", (rol,))
                    if not cursor.fetchone():
                        cursor.execute("INSERT INTO roles (nombre) VALUES (%s)", (rol,))
                        print(f"Rol {rol} creado")
                
                conexion.commit()
                
                # Obtener roles disponibles (excluyendo Administrador)
                cursor.execute("SELECT id, nombre FROM roles WHERE nombre != 'Administrador'")
                self.roles_info = {rol['nombre']: rol['id'] for rol in cursor.fetchall()}
                roles = list(self.roles_info.keys())
                
                # Verificar que haya al menos un rol disponible
                if not roles:
                    print("No se encontraron roles disponibles, agregando rol Vendedor por defecto")
                    # Si no hay roles disponibles, crear el rol Vendedor
                    cursor.execute("INSERT INTO roles (nombre) VALUES ('Vendedor')")
                    conexion.commit()
                    cursor.execute("SELECT id FROM roles WHERE nombre = 'Vendedor'")
                    vendedor_id = cursor.fetchone()['id']
                    self.roles_info = {'Vendedor': vendedor_id}
                    roles = ['Vendedor']
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar roles: {e}")
                self.roles_info = {}
            finally:
                db.close()
        
        return roles or ["Vendedor"]  # Default mínimo si no hay en DB

    def mostrar_tooltip(self, widget, mensaje):
        """Muestra un tooltip con los requisitos del campo"""
        if hasattr(self, '_tooltip'):
            self._tooltip.destroy()
        
        self._tooltip = ctk.CTkToplevel()
        self._tooltip.wm_overrideredirect(True)
        
        # Crear el contenido del tooltip
        label = ctk.CTkLabel(
            self._tooltip,
            text=mensaje,
            font=FUENTE_NORMAL,
            fg_color=COLOR_AZUL_OSCURO,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=5,
            padx=10,
            pady=5
        )
        label.pack()
        
        # Posicionar tooltip cerca del cursor/widget
        self._tooltip.update_idletasks()
        x = widget.winfo_rootx() + widget.winfo_width() + 5
        y = widget.winfo_rooty()
        self._tooltip.wm_geometry(f"+{x}+{y}")
        
        # Ocultar tooltip después de 5 segundos
        self._tooltip.after(5000, self._tooltip.destroy)

    def toggle_password_visibility(self, entry, btn):
        """Alterna la visibilidad de la contraseña"""
        if entry.cget('show') == '':
            entry.configure(show='*')
            btn.configure(image=self.iconos['mostrar_password'])
        else:
            entry.configure(show='')
            btn.configure(image=self.iconos['ocultar_password'])
    
    def validar_username(self, username):
        """Valida que el username no exista y cumpla requisitos"""
        if len(username) < LONGITUD_MIN_USER:
            return False, f"El usuario debe tener al menos {LONGITUD_MIN_USER} caracteres"
            
        if not all(c in CARACTERES_PERMITIDOS_USER for c in username):
            return False, "Caracteres no permitidos en el nombre de usuario"
            
        db = Database()
        conexion = db.connect()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute("SELECT id FROM usuarios WHERE username = %s", (username,))
                if cursor.fetchone():
                    return False, "El nombre de usuario ya existe"
            except Exception as e:
                return False, f"Error al validar usuario: {e}"
            finally:
                db.close()
        
        return True, ""

    def registrar_usuario(self, event=None):
        """Registra un nuevo usuario con validaciones mejoradas"""
        username = self.entries[0].get().strip()
        password = self.entries[1].get()
        rol_nombre = self.entries[2].get()
        codigo = self.entries[3].get()

        # Validaciones básicas
        if not all([username, password, codigo, rol_nombre]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        if codigo != CODIGO_REGISTRO:
            messagebox.showerror("Error", "Código de registro incorrecto")
            self.entries[3].delete(0, ctk.END)
            return

        # Validar username
        valido, mensaje = self.validar_username(username)
        if not valido:
            messagebox.showerror("Error", mensaje)
            return

        # Validar contraseña
        if not self.validar_formato_password(password):
            messagebox.showerror(
                "Error",
                TOOLTIP_PASSWORD  # Usamos el mismo mensaje que el tooltip
            )
            self.entries[1].delete(0, ctk.END)
            return

        # Obtener ID del rol seleccionado
        rol_id = self.roles_info.get(rol_nombre)
        if not rol_id:
            messagebox.showerror("Error", "Rol seleccionado no válido")
            return

        # Hashear la contraseña
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        hashed_str = hashed.decode('utf-8')

        db = Database()
        connection = db.connect()
        if connection:
            try:
                cursor = connection.cursor()
                
                # Insertar nuevo usuario usando id_rol
                query = "INSERT INTO usuarios (username, password, id_rol) VALUES (%s, %s, %s)"
                cursor.execute(query, (username, hashed_str, rol_id))
                connection.commit()
                
                messagebox.showinfo("Éxito", "Usuario registrado correctamente")
                self.ir_a_login()
                
            except Exception as e:
                connection.rollback()
                messagebox.showerror("Error", f"No se pudo registrar el usuario: {e}")
            finally:
                db.close()

    def validar_formato_password(self, password):
        """Valida que la contraseña cumpla con los requisitos básicos"""
        if len(password) < LONGITUD_MIN_PASS or len(password) > LONGITUD_MAX_PASS:
            return False
        
        if not any(c.isupper() for c in password):
            return False
        
        if not any(c.islower() for c in password):
            return False
        
        if not any(c.isdigit() for c in password):
            return False
        
        return True

    def ir_a_login(self):
        """Regresa a la ventana de login"""
        for entry in self.entries:
            if hasattr(entry, 'delete'):
                entry.delete(0, ctk.END)
            elif isinstance(entry, ctk.CTkComboBox):
                entry.set("")
        self.controller.show_frame("Login")
    
    def widgets(self):
        """Configura la interfaz gráfica"""
        self.configure(fg_color=COLOR_FONDO_FORMULARIOS, corner_radius=0)
        
        # Container principal para centrado
        container = ctk.CTkFrame(self, fg_color="transparent")
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        # Main frame
        frame_registro = ctk.CTkFrame(
            container,
            fg_color=COLOR_AZUL_OSCURO,
            border_width=1,
            corner_radius=12,
            width=400,
            height=630
        )
        frame_registro.grid(row=0, column=0, padx=20, pady=10)

        # Logo
        if self.iconos.get('logo'):
            ctk.CTkLabel(
                frame_registro, 
                image=self.iconos['logo'], 
                text=""
            ).place(x=125, y=20)

        # Campos del formulario
        campos = [
            {"texto": "Nombre de Usuario", "y": 200, "tooltip": TOOLTIP_USUARIO},
            {"texto": "Contraseña", "y": 280, "show": "*", "tooltip": TOOLTIP_PASSWORD},
            {"texto": "Rol del Usuario", "y": 360, "combo": True},
            {"texto": "Código de Registro", "y": 440, "show": "*", "tooltip": TOOLTIP_CODIGO}
        ]

        self.entries = []
        self.password_buttons = []

        for i, campo in enumerate(campos):
            # Label
            lbl = ctk.CTkLabel(
                frame_registro,
                text=campo["texto"],
                font=FUENTE_NORMAL_BOLD,
                text_color=COLOR_TEXTO_CLARO
            )
            lbl.place(x=100, y=campo["y"])

            if campo.get("combo"):
                # Frame para combo + icono
                combo_frame = ctk.CTkFrame(
                    frame_registro,
                    fg_color=COLOR_TRANSPARENTE,
                    width=240,
                    height=40
                )
                combo_frame.place(x=80, y=campo["y"]+30)
                
                # ComboBox para el rol
                combo = ctk.CTkComboBox(
                    combo_frame,
                    values=self.roles_disponibles,
                    font=FUENTE_NORMAL,
                    width=240,
                    height=40,
                    fg_color=COLOR_TEXTO_CLARO,
                    text_color=COLOR_TEXTO_OSCURO,
                    button_color=COLOR_AZUL_CLARO,
                    button_hover_color=COLOR_AZUL_CLARO_HOVER,
                    dropdown_font=FUENTE_NORMAL,
                    dropdown_fg_color=COLOR_TEXTO_CLARO,
                    dropdown_text_color=COLOR_TEXTO_OSCURO,
                    dropdown_hover_color=COLOR_AZUL_CLARO_HOVER,
                    state="readonly"
                )
                combo.pack(side="left")
                combo.set("")  # Deja en blanco por defecto
                self.entries.append(combo)
                
                # Icono de rol
                if self.iconos.get('rol'):
                    ctk.CTkLabel(
                        combo_frame,
                        text="",
                        image=self.iconos['rol'],
                        width=30,
                        height=30
                    ).pack(side="left", padx=(10, 0))
                
            elif campo.get("show"):
                # Frame para password + icono
                entry_frame = ctk.CTkFrame(
                    frame_registro,
                    fg_color=COLOR_TRANSPARENTE,
                    width=240,
                    height=40
                )
                entry_frame.place(x=80, y=campo["y"]+30)
                
                # Entry de password
                entry = ctk.CTkEntry(
                    entry_frame,
                    font=FUENTE_NORMAL,
                    width=240,
                    height=40,
                    fg_color=COLOR_TEXTO_CLARO,
                    text_color=COLOR_TEXTO_OSCURO,
                    border_color=COLOR_BORDE,
                    border_width=2,
                    show=campo.get("show", ""),
                    placeholder_text=campo["texto"]
                )
                entry.pack(side="left")
                
                # Configurar tooltip para focus
                if campo.get("tooltip"):
                    entry.bind("<FocusIn>", 
                              lambda e, msg=campo["tooltip"]: self.mostrar_tooltip(entry, msg))
                
                # Botón para mostrar/ocultar contraseña
                btn_show_password = ctk.CTkButton(
                    entry_frame,
                    text="",
                    width=30,
                    height=30,
                    image=self.iconos['mostrar_password'],
                    fg_color=COLOR_TRANSPARENTE,
                    hover_color=COLOR_AZUL_OSCURO_HOVER
                )
                btn_show_password.configure(
                    command=lambda e=entry, b=btn_show_password: self.toggle_password_visibility(e, b)
                )
                btn_show_password.pack(side="left", padx=(5, 0))
                self.password_buttons.append(btn_show_password)
                self.entries.append(entry)
            else:
                # Frame para usuario + icono
                entry_frame = ctk.CTkFrame(
                    frame_registro,
                    fg_color=COLOR_TRANSPARENTE,
                    width=240,
                    height=40
                )
                entry_frame.place(x=80, y=campo["y"]+30)
                
                # Entry de usuario
                entry = ctk.CTkEntry(
                    entry_frame,
                    font=FUENTE_NORMAL,
                    width=240,
                    height=40,
                    fg_color=COLOR_TEXTO_CLARO,
                    text_color=COLOR_TEXTO_OSCURO,
                    border_color=COLOR_BORDE,
                    border_width=2,
                    placeholder_text=campo["texto"]
                )
                entry.pack(side="left")
                
                # Configurar tooltip para focus
                if campo.get("tooltip"):
                    entry.bind("<FocusIn>", 
                              lambda e, msg=campo["tooltip"]: self.mostrar_tooltip(entry, msg))
                
                self.entries.append(entry)
                
                # Icono de usuario
                if self.iconos.get('usuario'):
                    ctk.CTkLabel(
                        entry_frame,
                        text="",
                        image=self.iconos['usuario'],
                        width=30,
                        height=30
                    ).pack(side="left", padx=(5, 0))
            
            # Configurar navegación con Enter
            if i < len(campos)-1:
                if not campo.get("combo"):
                    entry.bind("<Return>", lambda e, next_idx=i+1: self.entries[next_idx].focus() 
                              if not campos[next_idx].get("combo") else None)
            else:
                entry.bind("<Return>", self.registrar_usuario)

        # Botones
        btn_registrar = ctk.CTkButton(
            frame_registro,
            text="Registrar",
            font=FUENTE_NORMAL_BOLD,
            width=150,
            height=40,
            fg_color=COLOR_VERDE,
            text_color=COLOR_TEXTO_CLARO,
            hover_color=COLOR_VERDE_HOVER,
            corner_radius=8,
            command=self.registrar_usuario
        )
        btn_registrar.place(x=125, y=520)

        btn_regresar = ctk.CTkButton(
            frame_registro,
            text="Regresar",
            font=FUENTE_NORMAL_BOLD,
            width=150,
            height=40,
            fg_color=COLOR_AZUL_CLARO,
            text_color=COLOR_TEXTO_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            corner_radius=8,
            command=self.ir_a_login
        )
        btn_regresar.place(x=125, y=570)