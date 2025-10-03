import customtkinter as ctk
from tkinter import ttk
import datetime
from config import *
from utils import cargar_icono, actualizar_hora_y_fecha

class Pedidos(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.iconos = {}
        self.cargar_todos_los_iconos()
        self.crear_widgets()
    
    def cargar_todos_los_iconos(self):
        """Carga todos los iconos desde la carpeta 'iconos' con tamaños personalizados"""
        mapeo_iconos = {
            # Iconos para botones (más grandes)
            "agregar": ("agregar.png", 32, 32),
            "editar": ("editar.png", 32, 32),
            "eliminar": ("eliminar.png", 32, 32),
            "buscar": ("buscar.png", 28, 28),
            "registrar": ("registrar.png", 32, 32),
            "flecha_izquierda": ("flecha_izquierda.png", 28, 28),
            "flecha_derecha": ("flecha_derecha.png", 28, 28),
            "ver_pedidos": ("ver_pedidos.png", 32, 32),
            
            # Iconos para etiquetas (más pequeños)
            "pedidos": ("pedidos.png", 40, 40),
            "reloj": ("reloj.png", 50, 50)
        }
        
        for nombre_icono, (nombre_archivo, ancho, alto) in mapeo_iconos.items():
            self.iconos[nombre_icono] = cargar_icono(nombre_archivo, ancho, alto)

    def crear_widgets(self):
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

        # Título PEDIDOS con icono
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(0, 20), padx=30)

        # Contenedor para icono y título
        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)

        # Icono de pedidos
        icono_pedidos = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("pedidos"),
            compound="left"
        )
        icono_pedidos.pack(side="left", padx=(0, 10))

        label_titulo = ctk.CTkLabel(
            contenedor_titulo,
            text="PEDIDOS",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        )
        label_titulo.pack(side="left")

        # Crear un frame contenedor para dividir en dos columnas
        frame_contenido = ctk.CTkFrame(frame_principal, fg_color=COLOR_FONDO_FORMULARIOS)
        frame_contenido.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Frame izquierdo para formulario de pedidos (30% del ancho)
        frame_izquierdo = ctk.CTkFrame(frame_contenido, fg_color=COLOR_FONDO_FORMULARIOS)
        frame_izquierdo.pack(side="left", fill="both", padx=10, pady=10)
        
        # Frame derecho para tabla de pedidos (70% del ancho)
        frame_derecho = ctk.CTkFrame(frame_contenido, fg_color=COLOR_FONDO_FORMULARIOS)
        frame_derecho.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # ===== FRAME IZQUIERDO - FORMULARIO DE PEDIDOS =====
        label_pedidos = ctk.CTkLabel(
            frame_izquierdo,
            text="Registrar pedidos",
            font=FUENTE_SUBTITULO,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_pedidos.pack(anchor="w", padx=20, pady=(10, 20))

        # Campos del formulario
        campos = [
            ("N° Pedido:", "n_pedido"),
            ("Proveedor:", "proveedor", True),  # True indica que es un combobox
            ("Producto:", "producto", True),    # True indica que es un combobox
            ("Precio:", "precio"),
            ("Costo:", "costo"),
            ("Nueva Cant:", "nueva_cant")
        ]

        self.entry = {}
        for campo_info in campos:
            frame_campo = ctk.CTkFrame(frame_izquierdo, fg_color=COLOR_TRANSPARENTE)
            frame_campo.pack(fill="x", padx=20, pady=5)
            
            if len(campo_info) == 3:  # Es un combobox
                texto, campo, es_combo = campo_info
            else:
                texto, campo = campo_info
                es_combo = False
                
            label = ctk.CTkLabel(
                frame_campo,
                text=texto,
                font=FUENTE_NORMAL_BOLD,
                text_color=COLOR_TEXTO_OSCURO,
                width=100,
                anchor="w"
            )
            label.pack(side="top", anchor="w", pady=(0, 5))

            if es_combo:
                entry = ctk.CTkComboBox(
                    frame_campo,
                    width=280,
                    height=35,
                    fg_color=COLOR_TEXTO_CLARO,
                    text_color=COLOR_TEXTO_OSCURO,
                    border_color=COLOR_BORDE,
                    font=FUENTE_NORMAL,
                    dropdown_fg_color=COLOR_TEXTO_CLARO,
                    dropdown_text_color=COLOR_TEXTO_OSCURO,
                    dropdown_font=FUENTE_NORMAL,
                    button_color=COLOR_AZUL_CLARO,
                    button_hover_color=COLOR_AZUL_CLARO_HOVER,
                    values=["Opción 1", "Opción 2", "Opción 3"]  # Valores de ejemplo
                )
            else:
                entry = ctk.CTkEntry(
                    frame_campo,
                    width=280,
                    height=35,
                    fg_color=COLOR_TEXTO_CLARO,
                    text_color=COLOR_TEXTO_OSCURO,
                    border_color=COLOR_BORDE,
                    font=FUENTE_NORMAL
                )
                
                # Asignar valor predeterminado para N° Pedido (1)
                if campo == "n_pedido":
                    entry.insert(0, "1")
                
            entry.pack(side="top", fill="x")
            self.entry[campo] = entry

        # Frame para botones de acción
        frame_botones = ctk.CTkFrame(frame_izquierdo, fg_color=COLOR_TRANSPARENTE)
        frame_botones.pack(pady=20)

        # Botones de acción
        self.boton_agregar = ctk.CTkButton(
            frame_botones,
            text="Agregar",
            image=self.iconos.get("agregar"),
            compound="left",
            width=100,
            height=40,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_agregar.pack(side="left", padx=5)

        self.boton_registrar = ctk.CTkButton(
            frame_botones,
            text="Registrar",
            image=self.iconos.get("registrar"),
            compound="left",
            width=100,
            height=40,
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_registrar.pack(side="left", padx=5)

        self.boton_ver_pedidos = ctk.CTkButton(
            frame_botones,
            text="Ver pedidos",
            image=self.iconos.get("ver_pedidos"),
            compound="left",
            width=120,
            height=40,
            fg_color="orange",
            hover_color="light orange",
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_ver_pedidos.pack(side="left", padx=5)

        # ===== FRAME DERECHO - FECHA/HORA Y TABLA =====
        # Sección superior con fecha y hora
        frame_superior_derecho = ctk.CTkFrame(frame_derecho, fg_color=COLOR_TRANSPARENTE)
        frame_superior_derecho.pack(fill="x", padx=0, pady=(0, 10))

        # Fecha y hora con iconos dinámicos
        frame_fecha_hora = ctk.CTkFrame(frame_superior_derecho, fg_color=COLOR_TRANSPARENTE)
        frame_fecha_hora.pack(side="right", padx=20, pady=10, anchor="e")

        # Frame para fecha
        frame_fecha = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_fecha.pack(side="left", padx=5, anchor="center")

        # Icono de calendario con número del día
        dia_actual = datetime.datetime.now().day
        self.icono_calendario = ctk.CTkLabel(
            frame_fecha,
            text="",
            image=cargar_icono(dia_actual, 40, 40)
        )
        self.icono_calendario.pack(pady=(0, 2))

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
        frame_hora.pack(side="left", padx=5, anchor="center")

        # Icono de reloj
        icono_reloj = ctk.CTkLabel(
            frame_hora,
            text="",
            image=cargar_icono("reloj.png", 40, 40)
        )
        icono_reloj.pack(pady=(0, 2))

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

        # Tabla de pedidos
        frame_tabla = ctk.CTkFrame(frame_derecho, fg_color=COLOR_TREVIEW_FONDO)
        frame_tabla.pack(fill="both", expand=True, padx=0, pady=0)

        # Configurar columnas
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=("n_pedido", "proveedor", "producto", "cantidad", "fecha", "hora"),
            show="headings"
        )
        
        self.tabla.heading("n_pedido", text="N° Pedido")
        self.tabla.heading("proveedor", text="Proveedor")
        self.tabla.heading("producto", text="Producto")
        self.tabla.heading("cantidad", text="Cantidad")
        self.tabla.heading("fecha", text="Fecha")
        self.tabla.heading("hora", text="Hora")
        
        # Ajustar anchos de columna
        self.tabla.column("n_pedido", width=80)
        self.tabla.column("proveedor", width=150)
        self.tabla.column("producto", width=150)
        self.tabla.column("cantidad", width=100)
        self.tabla.column("fecha", width=100)
        self.tabla.column("hora", width=100)
        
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
        
        # Paginación en la parte inferior del treeview
        frame_paginacion = ctk.CTkFrame(frame_derecho, fg_color=COLOR_TRANSPARENTE)
        frame_paginacion.pack(side="bottom", fill="x", pady=5)
        
        # Frame para los controles de paginación (alineado a la derecha)
        controles_paginacion = ctk.CTkFrame(frame_paginacion, fg_color=COLOR_TRANSPARENTE)
        controles_paginacion.pack(side="right", padx=20)
        
        # Botón de flecha izquierda
        self.boton_pag_anterior = ctk.CTkButton(
            controles_paginacion,
            text="",
            image=self.iconos.get("flecha_izquierda"),
            width=30,
            height=30,
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL_BOLD
        )
        self.boton_pag_anterior.pack(side="left", padx=5)
        
        # label de página
        self.label_pagina = ctk.CTkLabel(
            controles_paginacion,
            text="Página 1 de 0",
            font=FUENTE_NORMAL,
            text_color=COLOR_TEXTO_OSCURO
        )
        self.label_pagina.pack(side="left", padx=10)
        
        # Botón de flecha derecha
        self.boton_pag_siguiente = ctk.CTkButton(
            controles_paginacion,
            text="",
            image=self.iconos.get("flecha_derecha"),
            width=30,
            height=30,
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_pag_siguiente.pack(side="left", padx=5)