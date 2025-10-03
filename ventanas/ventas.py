import customtkinter as ctk
from tkinter import ttk
import datetime
from config import *
from utils import cargar_icono, actualizar_hora_y_fecha

class Ventas(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.iconos = {}
        self.cargar_todos_los_iconos()
        self.widgets()
    
    def cargar_todos_los_iconos(self):
        """Carga todos los iconos desde la carpeta 'iconos' con tamaños personalizados"""
        mapeo_iconos = {
            # Iconos para botones (más grandes)
            "agregar": ("agregar.png", 32, 32),
            "editar": ("editar.png", 32, 32),
            "eliminar": ("eliminar.png", 32, 32),
            "limpiar": ("limpiar.png", 32, 32),
            "pagar": ("pagar.png", 32, 32),
            "ver_ventas": ("ver_ventas.png", 32, 32),
            "anular_factura": ("anular_factura.png", 32, 32),
            
            # Iconos para etiquetas (más pequeños)
            "factura": ("factura.png", 24, 24),
            "reloj": ("reloj.png", 40, 40),
            "moneda": ("moneda.png", 24, 24),
            "ventas": ("ventas.png", 40, 40),
            "perfil": ("perfil.png", 40, 40)
        }
        
        for nombre_icono, (nombre_archivo, ancho, alto) in mapeo_iconos.items():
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

        # Título VENTAS con icono
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(0, 20), padx=30)

        # Frame para icono y título
        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)

        # Icono de ventas
        icono_ventas = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("ventas"),
            compound="left"
        )
        icono_ventas.pack(side="left", padx=(0, 10))

        label_titulo = ctk.CTkLabel(
            contenedor_titulo,
            text="VENTA DE PRODUCTOS",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        )
        label_titulo.pack(side="left")

        # Frame para información (fecha/hora)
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

        # Frame para perfil de usuario
        frame_perfil = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_perfil.pack(side="left", padx=15, anchor="center")

        # Icono de perfil
        icono_perfil = ctk.CTkLabel(
            frame_perfil,
            text="",
            image=self.iconos.get("perfil")
        )
        icono_perfil.pack(pady=(0, 5))

        # Label para el nombre de usuario
        self.label_usuario = ctk.CTkLabel(
            frame_perfil,
            text=self.controller.get_current_username(),
            font=FUENTE_FECHA_HORA,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="center"
        )
        self.label_usuario.pack()

        # Frame para fecha (modificado)
        frame_fecha = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_fecha.pack(side="left", padx=15, anchor="center")

        # Icono de calendario con número del día (centrado)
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

        # Frame para hora (modificado)
        frame_hora = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_hora.pack(side="left", padx=15, anchor="center")

        # Icono de reloj (centrado)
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

        # Frame para selección de productos (movido arriba junto a los iconos)
        frame_entry = ctk.CTkFrame(
            frame_info,
            fg_color=COLOR_FONDO_FORMULARIOS
        )
        frame_entry.pack(side="left", fill="x", expand=True, padx=10, pady=10)

        # Cliente
        label_cliente = ctk.CTkLabel(
            frame_entry,
            text="Cliente:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_cliente.grid(row=0, column=0, padx=20, pady=10, sticky="w")

        self.combo_cliente = ctk.CTkOptionMenu(
            frame_entry,
            width=220,
            height=35,
            values=["Seleccione un cliente"],
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            button_color=COLOR_AZUL_CLARO,
            button_hover_color=COLOR_AZUL_CLARO_HOVER,
            font=FUENTE_NORMAL,
            dropdown_font=FUENTE_NORMAL
        )
        self.combo_cliente.grid(row=0, column=1, padx=5, pady=10, sticky="w")

        # Cantidad
        label_cantidad = ctk.CTkLabel(
            frame_entry,
            text="Cantidad:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_cantidad.grid(row=0, column=2, padx=20, pady=10, sticky="w")

        self.entry_cantidad = ctk.CTkEntry(
            frame_entry,
            width=100,
            height=35,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            font=FUENTE_NORMAL
        )
        self.entry_cantidad.grid(row=0, column=3, padx=5, pady=10, sticky="w")

        # Producto
        label_producto = ctk.CTkLabel(
            frame_entry,
            text="Producto:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_producto.grid(row=1, column=0, padx=20, pady=10, sticky="w")

        self.combo_producto = ctk.CTkOptionMenu(
            frame_entry,
            width=220,
            height=35,
            values=["Seleccione un producto"],
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            button_color=COLOR_AZUL_CLARO,
            button_hover_color=COLOR_AZUL_CLARO_HOVER,
            font=FUENTE_NORMAL,
            dropdown_font=FUENTE_NORMAL
        )
        self.combo_producto.grid(row=1, column=1, padx=5, pady=10, sticky="w")

        # Stock
        label_stock = ctk.CTkLabel(
            frame_entry,
            text="Stock:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_stock.grid(row=1, column=2, padx=20, pady=10, sticky="w")

        self.label_valor_stock = ctk.CTkLabel(
            frame_entry,
            text="0",
            width=100,
            height=35,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            corner_radius=6,
            font=FUENTE_NORMAL
        )
        self.label_valor_stock.grid(row=1, column=3, padx=5, pady=10, sticky="w")

        # Botones de acción
        frame_acciones = ctk.CTkFrame(frame_entry, fg_color=COLOR_TRANSPARENTE)
        frame_acciones.grid(row=0, column=4, rowspan=2, padx=20, pady=10, sticky="nsew")

        # Botón Agregar (verde)
        self.boton_agregar = ctk.CTkButton(
            frame_acciones,
            text="Agregar",
            image=self.iconos.get("agregar"),
            compound="top",
            width=80,
            height=80,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_agregar.grid(row=0, column=0, padx=5, pady=5)

        # Botón Editar
        self.boton_editar = ctk.CTkButton(
            frame_acciones,
            text="Editar",
            image=self.iconos.get("editar"),
            compound="top",
            width=80,
            height=80,
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_editar.grid(row=0, column=1, padx=5, pady=5)

        # Botón Eliminar (rojo)
        self.boton_eliminar = ctk.CTkButton(
            frame_acciones,
            text="Eliminar",
            image=self.iconos.get("eliminar"),
            compound="top",
            width=80,
            height=80,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_eliminar.grid(row=0, column=2, padx=5, pady=5)

        # Botón Limpiar (rojo)
        self.boton_limpiar = ctk.CTkButton(
            frame_acciones,
            text="Limpiar",
            image=self.iconos.get("limpiar"),
            compound="top",
            width=80,
            height=80,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_limpiar.grid(row=0, column=3, padx=5, pady=5)

        # Tabla de productos
        frame_tabla = ctk.CTkFrame(frame_principal, fg_color=COLOR_TREVIEW_FONDO)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=("factura", "cliente", "producto", "precio", "cantidad", "total"),
            show="headings"
        )
        
        # Configurar columnas
        self.tabla.heading("factura", text="Factura")
        self.tabla.heading("cliente", text="Cliente")
        self.tabla.heading("producto", text="Producto")
        self.tabla.heading("precio", text="Precio")
        self.tabla.heading("cantidad", text="Cantidad")
        self.tabla.heading("total", text="Total")
        
        # Ajustar anchos de columna
        self.tabla.column("factura", width=80)
        self.tabla.column("cliente", width=200)
        self.tabla.column("producto", width=250)
        self.tabla.column("precio", width=100)
        self.tabla.column("cantidad", width=100)
        self.tabla.column("total", width=100)
        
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
                    foreground=COLOR_TREVIEW_TEXTO,
                    fieldbackground=COLOR_TREVIEW_FONDO)
        estilo.configure("Treeview.Heading", 
                    font=FUENTE_TREVIEW_HEADING,
                    background=COLOR_TREVIEW_ENCABEZADO)

        # Frame inferior para botones y total
        frame_inferior = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_FONDO_FORMULARIOS,
            height=60
        )
        frame_inferior.pack(fill="x", padx=10, pady=10)

        # Botón Pagar (verde)
        self.boton_pagar = ctk.CTkButton(
            frame_inferior,
            text="Pagar",
            image=self.iconos.get("pagar"),
            compound="left",
            width=150,
            height=40,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_pagar.pack(side="left", padx=10, pady=10)

        # Botón Ver Ventas
        self.boton_ver_ventas = ctk.CTkButton(
            frame_inferior,
            text="Ver Ventas",
            image=self.iconos.get("ver_ventas"),
            compound="left",
            width=150,
            height=40,
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_ver_ventas.pack(side="left", padx=10, pady=10)

        # Botón Anular Factura (rojo)
        self.boton_anular = ctk.CTkButton(
            frame_inferior,
            text="Anular Factura",
            image=self.iconos.get("anular_factura"),
            compound="left",
            width=150,
            height=40,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_anular.pack(side="left", padx=10, pady=10)

        # Frame para factura y total a pagar
        frame_total = ctk.CTkFrame(frame_inferior, fg_color=COLOR_TRANSPARENTE)
        frame_total.pack(side="left", padx=20, pady=10, expand=True)

        # Factura - Icono y texto separados (reubicados)
        frame_factura = ctk.CTkFrame(frame_total, fg_color=COLOR_TRANSPARENTE)
        frame_factura.pack(side="left", padx=20)

        icono_factura = ctk.CTkLabel(
            frame_factura,
            text="",
            image=self.iconos.get("factura"),
            compound="left"
        )
        icono_factura.pack(side="left", padx=(0, 5))

        label_factura = ctk.CTkLabel(
            frame_factura,
            text="Factura: 1",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_factura.pack(side="left")

        # Subframe para alinear icono y texto del total
        subframe_total = ctk.CTkFrame(frame_total, fg_color=COLOR_TRANSPARENTE)
        subframe_total.pack(side="right", padx=40)

        icono_total = ctk.CTkLabel(
            subframe_total,
            text="",
            image=self.iconos.get("moneda"),
            compound="left"
        )
        icono_total.pack(side="left", padx=(0, 5))

        self.label_total = ctk.CTkLabel(
            subframe_total,
            text="Precio a Pagar: 0",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        )
        self.label_total.pack(side="left")