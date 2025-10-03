import customtkinter as ctk
from tkinter import ttk, messagebox
from config import *
from utils import cargar_icono
import mysql.connector
from database import Database

class Configuracion(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.iconos = {}
        self.cargar_todos_los_iconos()
        self.widgets()
    
    def cargar_todos_los_iconos(self):
        """Carga todos los iconos desde la carpeta 'iconos'"""
        mapeo_iconos = {
            "categorias": ("categorias.png", 100, 100),
            "mi_empresa": ("mi_empresa.png", 100, 100),
            "restaurar_db": ("restaurar_db.png", 100, 100),
            "copia_seguridad": ("copia_seguridad_db.png", 100, 100),
            "configuracion": ("configuracion.png", 40, 40)
        }
        
        for nombre_icono, (nombre_archivo, ancho, alto) in mapeo_iconos.items():
            self.iconos[nombre_icono] = cargar_icono(nombre_archivo, ancho, alto)

    def widgets(self):
        """Configura la interfaz gráfica con botones como tarjetas"""
        self.configure(fg_color=COLOR_FONDO_FORMULARIOS, corner_radius=0)
        
        # Frame principal
        frame_principal = ctk.CTkFrame(
            self,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=0
        )
        frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

        # Título
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(0, 20), padx=30)

        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)

        icono_config = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("configuracion"),
            compound="left"
        )
        icono_config.pack(side="left", padx=(20, 15))

        ctk.CTkLabel(
            contenedor_titulo,
            text="CONFIGURACIÓN",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        ).pack(side="left")

        # Contenedor de botones-tarjeta
        frame_contenedor = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=12
        )
        frame_contenedor.pack(fill="both", expand=True)
        
        # Configuración del grid - 2 filas x 2 columnas
        for i in range(2):
            frame_contenedor.grid_rowconfigure(i, weight=1, minsize=220)
        for i in range(2):
            frame_contenedor.grid_columnconfigure(i, weight=1, minsize=220)

        self.crear_botones_tarjeta(frame_contenedor)

    def crear_botones_tarjeta(self, parent):
        """Crea los botones con apariencia de tarjetas"""
        datos_tarjetas = [
            ("Categorías", "categorias", COLOR_REPORTE_VENTAS, COLOR_REPORTE_VENTAS_HOVER),
            ("Mi Empresa", "mi_empresa", COLOR_REPORTE_GANANCIAS, COLOR_REPORTE_GANANCIAS_HOVER),
            ("Restaurar DB", "restaurar_db", COLOR_REPORTE_INVENTARIO, COLOR_REPORTE_INVENTARIO_HOVER),
            ("Copia de\nseguridad DB", "copia_seguridad", COLOR_REPORTE_COSTO_VENTAS, COLOR_REPORTE_COSTO_VENTAS_HOVER)
        ]
        
        for i, (titulo, icono, color, hover_color) in enumerate(datos_tarjetas):
            row, col = divmod(i, 2)
            
            # Crear botón-tarjeta con efecto hover nativo
            boton_tarjeta = ctk.CTkButton(
                parent,
                text=titulo,
                image=self.iconos.get(icono),
                compound="top",
                fg_color=color,
                hover_color=hover_color,
                text_color=COLOR_TEXTO_CLARO,
                font=FUENTE_NORMAL_BOLD,
                corner_radius=10,
                width=200,
                height=200,
                anchor="center",
                cursor="hand2",
                command=lambda t=titulo: self.abrir_opcion(t)
            )
            boton_tarjeta.grid(row=row, column=col, padx=20, pady=20, sticky="nsew")
    
    def abrir_opcion(self, opcion):
        """Maneja el clic en cada opción de configuración"""
        if opcion == "Categorías":
            self.mostrar_categorias()
        else:
            print(f"Opción seleccionada: {opcion}")

    def mostrar_categorias(self):
        """Muestra la ventana emergente de gestión de categorías"""
        # Crear ventana emergente
        self.ventana_categorias = ctk.CTkToplevel(self)
        self.ventana_categorias.title("Gestión de Categorías")
        self.ventana_categorias.geometry("650x500")
        self.ventana_categorias.resizable(False, False)
        self.ventana_categorias.transient(self)  # Para que quede sobre la ventana principal
        self.ventana_categorias.grab_set()  # Modal
        self.ventana_categorias.configure(fg_color=COLOR_FONDO_FORMULARIOS)
        
        # Título
        frame_titulo = ctk.CTkFrame(
            self.ventana_categorias,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(10, 20), padx=20)

        ctk.CTkLabel(
            frame_titulo,
            text="CREAR CATEGORÍA DE PRODUCTO",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO,
            padx=20,
            pady=10
        ).pack()

        # Contenedor del formulario
        frame_formulario = ctk.CTkFrame(
            self.ventana_categorias,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=12
        )
        frame_formulario.pack(fill="x", padx=20, pady=(0, 20))

        # Campo Nombre
        ctk.CTkLabel(
            frame_formulario,
            text="Nombre:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        ).pack(anchor="w", padx=20, pady=(20, 5))

        self.entry_nombre_categoria = ctk.CTkEntry(
            frame_formulario,
            font=FUENTE_NORMAL,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            border_width=1,
            corner_radius=8,
            width=400
        )
        self.entry_nombre_categoria.pack(anchor="w", padx=20, pady=(0, 20))

        # Botones Guardar y Eliminar
        frame_botones = ctk.CTkFrame(
            frame_formulario,
            fg_color=COLOR_TRANSPARENTE
        )
        frame_botones.pack(fill="x", padx=20, pady=(0, 20))

        btn_guardar = ctk.CTkButton(
            frame_botones,
            text="Guardar",
            font=FUENTE_NORMAL_BOLD,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            width=120,
            height=40,
            command=self.guardar_categoria
        )
        btn_guardar.pack(side="left", padx=(0, 10))

        btn_eliminar = ctk.CTkButton(
            frame_botones,
            text="Eliminar",
            font=FUENTE_NORMAL_BOLD,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            width=120,
            height=40,
            command=self.eliminar_categoria
        )
        btn_eliminar.pack(side="left")

        # Tabla de categorías (vacía)
        frame_tabla = ctk.CTkFrame(
            self.ventana_categorias,
            fg_color=COLOR_FONDO_FORMULARIOS,
            corner_radius=12
        )
        frame_tabla.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Estilo para el Treeview
        estilo = ttk.Style()
        estilo.configure("Treeview.Heading", 
                        font=FUENTE_TREVIEW_HEADING,
                        background=COLOR_TREVIEW_ENCABEZADO,
                        foreground=COLOR_TEXTO_OSCURO)
        estilo.configure("Treeview", 
                        font=FUENTE_TREVIEW,
                        background=COLOR_TREVIEW_FONDO,
                        foreground=COLOR_TREVIEW_TEXTO,
                        fieldbackground=COLOR_TREVIEW_FONDO)
        estilo.map("Treeview", 
                 background=[('selected', COLOR_TREVIEW_SELECCION)],
                 foreground=[('selected', COLOR_TEXTO_CLARO)])

        # Crear Treeview vacío
        self.tree_categorias = ttk.Treeview(
            frame_tabla,
            columns=("id", "nombre"),
            show="headings",
            selectmode="browse",
            style="Treeview"
        )

        # Configurar columnas
        self.tree_categorias.heading("id", text="Id")
        self.tree_categorias.heading("nombre", text="Nombre")
        self.tree_categorias.column("id", width=50, anchor="center")
        self.tree_categorias.column("nombre", width=400, anchor="w")

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree_categorias.yview)
        self.tree_categorias.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.tree_categorias.pack(fill="both", expand=True, padx=10, pady=10)

        self.cargar_categorias()

    def cargar_categorias(self):
        """Carga todas las categorías desde la base de datos"""
        try:
            db = Database()
            conn = db.connect()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, nombre FROM categorias ORDER BY nombre")
                categorias = cursor.fetchall()
                
                # Limpiar la tabla actual
                for item in self.tree_categorias.get_children():
                    self.tree_categorias.delete(item)
                
                # Insertar todas las categorías
                for categoria in categorias:
                    self.tree_categorias.insert("", "end", values=categoria)
                
                conn.close()
        except Exception as e:
            print(f"Error al cargar categorías: {e}")

    def guardar_categoria(self):
        """Guarda una nueva categoría"""
        nombre = self.entry_nombre_categoria.get().strip()
        if not nombre:
            print("Error: El nombre de la categoría no puede estar vacío")
            return
        
        try:
            db = Database()
            conn = db.connect()
            if conn:
                cursor = conn.cursor()
                cursor.execute("INSERT INTO categorias (nombre) VALUES (%s)", (nombre,))
                conn.commit()
                print(f"Categoría guardada: {nombre}")
                
                # Limpiar el campo después de guardar
                self.entry_nombre_categoria.delete(0, "end")
                
                # Actualizar la tabla mostrando todas las categorías
                self.cargar_categorias()
                
                conn.close()
        except mysql.connector.IntegrityError:
            print("Error: Ya existe una categoría con ese nombre")
        except Exception as e:
            print(f"Error al guardar categoría: {e}")

    def eliminar_categoria(self):
        """Elimina la categoría seleccionada"""
        seleccionado = self.tree_categorias.selection()
        if not seleccionado:
            print("Error: No se ha seleccionado ninguna categoría")
            return
        
        try:
            item = self.tree_categorias.item(seleccionado)
            nombre_categoria = item['values'][1]
            
            # Preguntar confirmación antes de eliminar
            respuesta = messagebox.askyesno(
                "Confirmar eliminación",
                f"¿Está seguro que desea eliminar la categoría '{nombre_categoria}'?"
            )
            
            if not respuesta:
                return
            
            id_categoria = item['values'][0]
            
            db = Database()
            conn = db.connect()
            if conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM categorias WHERE id = %s", (id_categoria,))
                conn.commit()
                print(f"Categoría eliminada: {nombre_categoria}")
                
                # Actualizar la tabla mostrando todas las categorías
                self.cargar_categorias()
                
                conn.close()
        except Exception as e:
            print(f"Error al eliminar categoría: {e}")