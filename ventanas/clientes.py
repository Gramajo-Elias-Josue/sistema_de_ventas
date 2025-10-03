import customtkinter as ctk
from tkinter import ttk
import datetime
from config import *
from utils import cargar_icono, actualizar_hora_y_fecha

class Clientes(ctk.CTkFrame):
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
            
            # Iconos para etiquetas (más pequeños)
            "clientes": ("clientes.png", 40, 40),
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

        # Título CLIENTES con icono
        frame_titulo = ctk.CTkFrame(
            frame_principal,
            fg_color=COLOR_AZUL_OSCURO,
            corner_radius=12
        )
        frame_titulo.pack(fill="x", pady=(0, 20), padx=30)

        # Contenedor para icono y título
        contenedor_titulo = ctk.CTkFrame(frame_titulo, fg_color=COLOR_TRANSPARENTE)
        contenedor_titulo.pack(pady=10)

        # Icono de clientes
        icono_clientes = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("clientes"),
            compound="left"
        )
        icono_clientes.pack(side="left", padx=(0, 10))

        label_titulo = ctk.CTkLabel(
            contenedor_titulo,
            text="CLIENTES",
            font=FUENTE_TITULO,
            text_color=COLOR_TEXTO_CLARO
        )
        label_titulo.pack(side="left")

        # Crear un frame contenedor para dividir en dos columnas
        frame_contenido = ctk.CTkFrame(frame_principal, fg_color=COLOR_FONDO_FORMULARIOS)
        frame_contenido.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Frame izquierdo para formulario de clientes (30% del ancho)
        frame_izquierdo = ctk.CTkFrame(frame_contenido, fg_color=COLOR_FONDO_FORMULARIOS)
        frame_izquierdo.pack(side="left", fill="both", padx=10, pady=10)
        
        # Frame derecho para búsqueda y tabla (70% del ancho)
        frame_derecho = ctk.CTkFrame(frame_contenido, fg_color=COLOR_FONDO_FORMULARIOS)
        frame_derecho.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        # ===== FRAME IZQUIERDO - FORMULARIO DE CLIENTES =====
        label_clientes = ctk.CTkLabel(
            frame_izquierdo,
            text="Datos del Cliente",
            font=FUENTE_SUBTITULO,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_clientes.pack(anchor="w", padx=20, pady=(10, 20))

        # Campos del formulario
        campos = [
            ("Nombre:", "nombre"),
            ("DNI:", "dni"),
            ("Celular:", "celular"),
            ("Dirección:", "direccion"),
            ("Correo:", "correo")
        ]

        self.entry = {}
        for texto, campo in campos:
            frame_campo = ctk.CTkFrame(frame_izquierdo, fg_color=COLOR_TRANSPARENTE)
            frame_campo.pack(fill="x", padx=20, pady=5)
            
            label = ctk.CTkLabel(
                frame_campo,
                text=texto,
                font=FUENTE_NORMAL_BOLD,
                text_color=COLOR_TEXTO_OSCURO,
                width=80,
                anchor="w"
            )
            label.pack(side="top", anchor="w", pady=(0, 5))

            entry = ctk.CTkEntry(
                frame_campo,
                width=280,
                height=35,
                fg_color=COLOR_TEXTO_CLARO,
                text_color=COLOR_TEXTO_OSCURO,
                border_color=COLOR_BORDE,
                font=FUENTE_NORMAL
            )
            entry.pack(side="top", fill="x")
            self.entry[campo] = entry

        # Frame para botones de acción
        frame_botones = ctk.CTkFrame(frame_izquierdo, fg_color=COLOR_TRANSPARENTE)
        frame_botones.pack(pady=20)

        # Botones de acción
        self.boton_ingresar = ctk.CTkButton(
            frame_botones,
            text="Ingresar",
            image=self.iconos.get("registrar"),
            compound="left",
            width=100,
            height=40,
            fg_color=COLOR_VERDE,
            hover_color=COLOR_VERDE_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_ingresar.pack(side="left", padx=5)

        self.boton_eliminar = ctk.CTkButton(
            frame_botones,
            text="Eliminar",
            image=self.iconos.get("eliminar"),
            compound="left",
            width=100,
            height=40,
            fg_color=COLOR_ROJO,
            hover_color=COLOR_ROJO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_eliminar.pack(side="left", padx=5)

        self.boton_modificar = ctk.CTkButton(
            frame_botones,
            text="Modificar",
            image=self.iconos.get("editar"),
            compound="left",
            width=100,
            height=40,
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_modificar.pack(side="left", padx=5)

        # ===== FRAME DERECHO - BÚSQUEDA Y TABLA =====
        # Sección de búsqueda en la parte superior
        frame_superior_derecho = ctk.CTkFrame(frame_derecho, fg_color=COLOR_TRANSPARENTE)
        frame_superior_derecho.pack(fill="x", padx=0, pady=(0, 10))

        # Sección de búsqueda
        frame_busqueda = ctk.CTkFrame(frame_superior_derecho, fg_color=COLOR_TRANSPARENTE)
        frame_busqueda.pack(side="left", fill="y", expand=True)  # Añadido expand=True

        label_buscar = ctk.CTkLabel(
            frame_busqueda,
            text="Buscar:",
            font=FUENTE_NORMAL_BOLD,
            text_color=COLOR_TEXTO_OSCURO
        )
        label_buscar.pack(side="left", padx=(20, 10))

        # Campo de búsqueda
        self.entry_busqueda = ctk.CTkEntry(
            frame_busqueda,
            width=220,
            height=35,
            fg_color=COLOR_TEXTO_CLARO,
            text_color=COLOR_TEXTO_OSCURO,
            border_color=COLOR_BORDE,
            font=FUENTE_NORMAL
        )
        self.entry_busqueda.pack(side="left", padx=0)

        self.boton_buscar = ctk.CTkButton(
            frame_busqueda,
            text="",
            image=self.iconos.get("buscar"),
            width=35,
            height=35,
            fg_color=COLOR_AZUL_CLARO,
            hover_color=COLOR_AZUL_CLARO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            corner_radius=8,
            font=FUENTE_NORMAL
        )
        self.boton_buscar.pack(side="left", padx=5)

        # Fecha y hora con iconos dinámicos - MODIFICADO PARA MEJOR COMPORTAMIENTO
        frame_fecha_hora = ctk.CTkFrame(frame_superior_derecho, fg_color=COLOR_TRANSPARENTE)
        frame_fecha_hora.pack(side="right", padx=20, pady=10, anchor="e")  # Añadido anchor="e"

        # Frame para fecha (modificado)
        frame_fecha = ctk.CTkFrame(frame_fecha_hora, fg_color=COLOR_TRANSPARENTE)
        frame_fecha.pack(side="left", padx=5, anchor="center")  # Reducido padx

        # Icono de calendario con número del día (centrado)
        dia_actual = datetime.datetime.now().day
        self.icono_calendario = ctk.CTkLabel(
            frame_fecha,
            text="",
            image=cargar_icono(dia_actual, 40, 40)  # Tamaño reducido a 40x40
        )
        self.icono_calendario.pack(pady=(0, 2))  # Reducido espacio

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
        frame_hora.pack(side="left", padx=5, anchor="center")  # Reducido padx

        # Icono de reloj (centrado)
        icono_reloj = ctk.CTkLabel(
            frame_hora,
            text="",
            image=cargar_icono("reloj.png", 40, 40)  # Tamaño reducido a 40x40
        )
        icono_reloj.pack(pady=(0, 2))  # Reducido espacio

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

        # Tabla de resultados
        frame_tabla = ctk.CTkFrame(frame_derecho, fg_color=COLOR_TREVIEW_FONDO)
        frame_tabla.pack(fill="both", expand=True, padx=0, pady=0)

        # Configurar columnas
        self.tabla = ttk.Treeview(
            frame_tabla,
            columns=("id", "nombre", "cedula", "celular", "direccion"),
            show="headings"
        )
        
        self.tabla.heading("id", text="ID")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("cedula", text="DNI")
        self.tabla.heading("celular", text="Celular")
        self.tabla.heading("direccion", text="Dirección")
        
        # Ajustar anchos de columna
        self.tabla.column("id", width=50)
        self.tabla.column("nombre", width=200)
        self.tabla.column("cedula", width=120)
        self.tabla.column("celular", width=120)
        self.tabla.column("direccion", width=250)
        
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
        frame_paginacion.pack(side="bottom", fill="x", pady=5, anchor="e")
        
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