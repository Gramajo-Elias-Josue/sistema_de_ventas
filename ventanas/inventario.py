import customtkinter as ctk
from tkinter import ttk
import datetime
from config import *
from utils import cargar_icono
from utils import actualizar_hora_y_fecha

class Inventario(ctk.CTkFrame):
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
            "buscar": ("buscar.png", 28, 28),
            "editar": ("editar.png", 28, 28),
            "eliminar": ("eliminar.png", 28, 28),
            "registrar": ("registrar.png", 28, 28),
            "excel": ("excel.png", 28, 28),
            "flecha_derecha": ("flecha_derecha.png", 28, 28),
            "flecha_izquierda": ("flecha_izquierda.png", 28, 28),
            
            # Iconos para labels (más pequeños)
            "reloj": ("reloj.png", 50, 50),
            "inventario": ("inventario.png", 40, 40),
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
        frame_principal.pack(fill="both", expand=True, padx=20, pady=20)

        # Título INVENTARIOS con icono
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(0, 20), padx=30)

        # Contenedor para icono y título
        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)

        # Icono de inventario
        icono_inventario = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("inventario"),
            compound="left"
        )
        icono_inventario.pack(side="left", padx=(0, 10))

        label_titulo = ctk.CTkLabel(
            contenedor_titulo,
            text="INVENTARIOS",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        )
        label_titulo.pack(side="left")

        # Frame para controles (botones y búsqueda)
        frame_controles = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_FONDO_FORMULARIOS
        )
        frame_controles.pack(fill="x", padx=10, pady=5)

        # Botones de acción con tamaño aumentado
        boton_registrar = ctk.CTkButton(
            frame_controles,
            text="Registrar",
            width=130,
            height=35,
            image=self.iconos.get("registrar"),
            compound="left",
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            font=FUENTE_NORMAL
        )
        boton_registrar.pack(side="left", padx=5)

        boton_editar = ctk.CTkButton(
            frame_controles,
            text="Editar",
            width=130,
            height=35,
            image=self.iconos.get("editar"),
            compound="left",
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            font=FUENTE_NORMAL
        )
        boton_editar.pack(side="left", padx=5)

        boton_eliminar = ctk.CTkButton(
            frame_controles,
            text="Eliminar",
            width=130,
            height=35,
            image=self.iconos.get("eliminar"),
            compound="left",
            fg_color=COLOR_ERROR,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            font=FUENTE_NORMAL
        )
        boton_eliminar.pack(side="left", padx=5)

        # Campo de búsqueda
        entry_busqueda = ctk.CTkEntry(
            frame_controles,
            width=200,
            height=35,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            font=FUENTE_NORMAL
        )
        entry_busqueda.pack(side="left", padx=10)

        boton_buscar = ctk.CTkButton(
            frame_controles,
            text="",
            width=40,
            height=35,
            image=self.iconos.get("buscar"),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            font=FUENTE_NORMAL
        )
        boton_buscar.pack(side="left")

        # Frame contenedor para alinear fecha/hora a la derecha
        frame_derecha = ctk.CTkFrame(frame_controles, fg_color=COLOR_TRANSPARENTE)
        frame_derecha.pack(side="right", padx=10)
        
        # Frame para fecha y hora (modificado)
        frame_fecha_hora = ctk.CTkFrame(frame_derecha, fg_color=COLOR_TRANSPARENTE)
        frame_fecha_hora.pack(side="right", anchor="e")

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
        icono_perfil.pack(pady=(0, 2))

        # Label para el nombre de usuario
        self.label_usuario = ctk.CTkLabel(
            frame_perfil,
            text=self.controller.get_current_username(),
            font=FUENTE_FECHA_HORA,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="center"
        )
        self.label_usuario.pack()

        # Frame para fecha
        frame_fecha = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_fecha.pack(side="left", padx=15, anchor="center")

        # Icono de calendario con número del día (centrado)
        self.icono_calendario = ctk.CTkLabel(
            frame_fecha,
            text="",
            image=cargar_icono(dia_actual, 40, 40)  # Tamaño reducido
        )
        self.icono_calendario.pack(pady=(0, 2))  # Espacio reducido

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

        # Icono de reloj (centrado)
        icono_reloj = ctk.CTkLabel(
            frame_hora,
            text="",
            image=cargar_icono("reloj.png", 40, 40)  # Tamaño reducido
        )
        icono_reloj.pack(pady=(0, 2))  # Espacio reducido

        self.label_hora = ctk.CTkLabel(
            frame_hora,
            text="",
            font=FUENTE_FECHA_HORA,
            text_color=COLOR_TEXTO_OSCURO,
            anchor="center"
        )
        self.label_hora.pack()
        
        # Iniciar la actualización
        actualizar_hora_y_fecha(
            label_hora=self.label_hora,
            label_fecha=self.label_fecha,
            icono_calendario=self.icono_calendario 
        )

        # Frame para la tabla
        frame_tabla = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_FONDO_FORMULARIOS
        )
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        # Crear Treeview
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=("id", "producto", "proveedor", "precio", "costo", "stock"),
            show="headings"
        )
        
        # Configurar columnas
        self.tabla.heading("id", text="Id")
        self.tabla.heading("producto", text="Producto")
        self.tabla.heading("proveedor", text="Proveedor")
        self.tabla.heading("precio", text="Precio")
        self.tabla.heading("costo", text="Costo")
        self.tabla.heading("stock", text="Stock")
        
        # Ajustar anchos de columna
        self.tabla.column("id", width=50)
        self.tabla.column("producto", width=200)
        self.tabla.column("proveedor", width=200)
        self.tabla.column("precio", width=100)
        self.tabla.column("costo", width=100)
        self.tabla.column("stock", width=100)
        
        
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

        # Frame inferior
        frame_inferior = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_FONDO_FORMULARIOS
        )
        frame_inferior.pack(fill="x", padx=10, pady=10)

        # Botón exportar
        boton_exportar = ctk.CTkButton(
            frame_inferior,
            text="Exportar Inventario",
            width=180,
            height=35,
            image=self.iconos.get("excel"),
            compound="left",
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            font=FUENTE_NORMAL
        )
        boton_exportar.pack(side="left", padx=5, pady=5)

        # Paginación reorganizada
        frame_paginacion = ctk.CTkFrame(
            frame_inferior,
            fg_color=COLOR_TRANSPARENTE
        )
        frame_paginacion.pack(side="right")

        # Botón anterior
        boton_anterior = ctk.CTkButton(
            frame_paginacion,
            text="",
            width=35,
            height=35,
            image=self.iconos.get("flecha_izquierda"),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            font=FUENTE_NORMAL
        )
        boton_anterior.pack(side="left", padx=2)

        # label de página
        label_pagina = ctk.CTkLabel(
            frame_paginacion,
            text="Página 1 de 0",
            text_color=COLOR_TEXTO_OSCURO,
            font=FUENTE_NORMAL
        )
        label_pagina.pack(side="left", padx=5)

        # Botón siguiente
        boton_siguiente = ctk.CTkButton(
            frame_paginacion,
            text="",
            width=35,
            height=35,
            image=self.iconos.get("flecha_derecha"),
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            font=FUENTE_NORMAL
        )
        boton_siguiente.pack(side="left", padx=2)