import customtkinter as ctk
from config import *
from utils import cargar_icono

class Estadisticas(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.iconos = {}
        self.cargar_todos_los_iconos()
        self.widgets()
    
    def cargar_todos_los_iconos(self):
        """Carga todos los iconos desde la carpeta 'iconos'"""
        mapeo_iconos = {
            "ventas_totales": ("reporte_ventas_totales.png", 100, 100),
            "ganancias": ("reporte_ganancias.png", 100, 100),
            "costo_inventario": ("reporte_costo_total_inventario.png", 100, 100),
            "costo_ventas": ("reporte_costo_total_ventas.png", 100, 100),
            "ventas_mes": ("grafico_ventas_por_mes.png", 100, 100),
            "ganancias_mes": ("grafico_ganancias_por_mes.png", 100, 100),
            "categorias": ("grafico_por_categorias.png", 100, 100),
            "sucursal": ("grafico_por_sucursal.png", 100, 100),
            "estadisticas": ("estadisticas.png", 40, 40)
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

        icono_estadisticas = ctk.CTkLabel(
            contenedor_titulo,
            text="",
            image=self.iconos.get("estadisticas"),
            compound="left"
        )
        icono_estadisticas.pack(side="left", padx=(20, 15))

        ctk.CTkLabel(
            contenedor_titulo,
            text="ESTADÍSTICAS",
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
        
        # Configuración del grid
        for i in range(2):
            frame_contenedor.grid_rowconfigure(i, weight=1, minsize=220)
        for i in range(4):
            frame_contenedor.grid_columnconfigure(i, weight=1, minsize=220)

        self.crear_botones_tarjeta(frame_contenedor)

    def crear_botones_tarjeta(self, parent):
        """Crea los botones con apariencia de tarjetas"""
        datos_tarjetas = [
            ("Reporte\nventas totales", "ventas_totales", COLOR_REPORTE_VENTAS, COLOR_REPORTE_VENTAS_HOVER),
            ("Reporte ganancias", "ganancias", COLOR_REPORTE_GANANCIAS, COLOR_REPORTE_GANANCIAS_HOVER),
            ("Reporte costo\ntotal inventario", "costo_inventario", COLOR_REPORTE_INVENTARIO, COLOR_REPORTE_INVENTARIO_HOVER),
            ("Reporte costo\ntotal ventas", "costo_ventas", COLOR_REPORTE_COSTO_VENTAS, COLOR_REPORTE_COSTO_VENTAS_HOVER),
            ("Gráfico\nVentas por Mes", "ventas_mes", COLOR_GRAFICO_VENTAS_MES, COLOR_GRAFICO_VENTAS_MES_HOVER),
            ("Gráfico\nGanancias por Mes", "ganancias_mes", COLOR_GRAFICO_GANANCIAS_MES, COLOR_GRAFICO_GANANCIAS_MES_HOVER),
            ("Gráfico\npor Categorías", "categorias", COLOR_GRAFICO_CATEGORIAS, COLOR_GRAFICO_CATEGORIAS_HOVER),
            ("Gráfico\npor Sucursal", "sucursal", COLOR_GRAFICO_SUCURSAL, COLOR_GRAFICO_SUCURSAL_HOVER)
        ]
        
        for i, (titulo, icono, color, hover_color) in enumerate(datos_tarjetas):
            row, col = divmod(i, 4)
            
            # Crear botón-tarjeta con efecto hover nativo
            boton_tarjeta = ctk.CTkButton(
                parent,
                text=titulo,
                image=self.iconos.get(icono),
                compound="top",
                fg_color=color,
                hover_color=hover_color,
                text_color=COLOR_TEXTO_CLARO,
                font=("Roboto", 14, "bold"),
                corner_radius=10,
                width=200,
                height=200,
                anchor="center",
                cursor="hand2",
                command=lambda t=titulo: self.abrir_reporte(t)
            )
            boton_tarjeta.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
    
    def abrir_reporte(self, titulo):
        """Abre la ventana de reporte correspondiente"""
        print(f"Abriendo {titulo}")