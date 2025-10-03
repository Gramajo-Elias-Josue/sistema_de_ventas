import customtkinter as ctk
from PIL import Image
import os
from config import *
from ventanas.inventario import Inventario
from ventanas.ventas import Ventas
from ventanas.clientes import Clientes
from ventanas.proveedor import Proveedor
from ventanas.pedidos import Pedidos
from ventanas.gastos import Gastos  # Nuevo módulo
from ventanas.estadisticas import Estadisticas  
from ventanas.usuarios import Usuarios 
from ventanas.configuracion import Configuracion 
from utils import cargar_icono, centrar_ventana
from tkinter import messagebox

class Container(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.current_frame = None
        self.boton_activo = None  # Para controlar el botón activo
        self.iconos = self.cargar_iconos()  # Cargar todos los iconos
        
        # Variables de control - inicia contraído
        self.sidebar_visible = False
        self.ancho_sidebar = 240
        
        # Configuración inicial
        self.crear_widgets()
        
        # Mostrar ventana inicial según el rol del usuario
        self.mostrar_ventana_inicial()
        
        # Centrar la ventana principal
        self.after(100, lambda: centrar_ventana(controller))
    
    def crear_widgets(self):
        """Configura todos los widgets de la interfaz"""
        # Configuración del frame principal
        self.configure(fg_color=COLOR_FONDO_FORMULARIOS, corner_radius=0)
        
        # Contenedor izquierdo fijo para el botón menú
        self.contenedor_izquierdo = ctk.CTkFrame(
            self, 
            width=40, 
            fg_color=COLOR_AZUL_OSCURO, 
            corner_radius=0
        )
        self.contenedor_izquierdo.pack(side=ctk.LEFT, fill=ctk.Y)
        
        # Botón menú hamburguesa
        self.boton_menu = ctk.CTkButton(
            self.contenedor_izquierdo,
            text="",
            image=self.iconos.get("menu"),
            command=self.alternar_sidebar,
            width=30,
            height=30,
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER,
            text_color=COLOR_TEXTO_CLARO
        )
        self.boton_menu.pack(pady=10, padx=5, anchor=ctk.NW)
        
        # Espaciador para empujar los botones hacia abajo
        ctk.CTkLabel(self.contenedor_izquierdo, text="", height=0).pack(expand=True, fill=ctk.Y)
        
        # Botón de usuarios
        self.boton_usuarios = ctk.CTkButton(
            self.contenedor_izquierdo,
            text="",
            image=self.iconos.get("usuarios"),
            width=30,
            height=30,
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            command=self.mostrar_usuarios
        )
        self.boton_usuarios.pack(pady=(0, 10), padx=5, anchor=ctk.NW)
        
        # Botón de configuración
        self.boton_config = ctk.CTkButton(
            self.contenedor_izquierdo,
            text="",
            image=self.iconos.get("configuracion"),
            width=30,
            height=30,
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            command=self.mostrar_configuracion
        )
        self.boton_config.pack(pady=(0, 10), padx=5, anchor=ctk.NW)
        
        # Botón de cerrar sesión (nuevo)
        self.boton_cerrar = ctk.CTkButton(
            self.contenedor_izquierdo,
            text="",
            image=self.iconos.get("cerrar"),
            width=30,
            height=30,
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER,
            text_color=COLOR_TEXTO_CLARO,
            command=self.cerrar_sesion
        )
        self.boton_cerrar.pack(pady=(0, 10), padx=5, anchor=ctk.NW)
        
        # Sidebar (menú lateral)
        self.sidebar = ctk.CTkFrame(
            self, 
            width=self.ancho_sidebar, 
            fg_color=COLOR_AZUL_OSCURO, 
            corner_radius=0
        )
        
        # Espacio superior en el sidebar
        ctk.CTkLabel(self.sidebar, text="", height=30).pack()
        
        # Opciones del menú con sus respectivas funciones (quitamos "cerrar")
        self.opciones_menu = {
            "ventas": ("Ventas", self.mostrar_ventas),
            "inventario": ("Inventario", self.mostrar_inventario),
            "clientes": ("Clientes", self.mostrar_clientes),
            "proveedor": ("Proveedores", self.mostrar_proveedor),
            "pedidos": ("Pedidos", self.mostrar_pedidos),
            "gastos": ("Gastos", self.mostrar_gastos),  # Nuevo módulo
            "estadisticas": ("Estadísticas", self.mostrar_estadisticas)
        }
        
        # Crear botones del sidebar
        self.botones_sidebar = {}
        for nombre_icono, (texto_opcion, comando) in self.opciones_menu.items():
            boton = ctk.CTkButton(
                self.sidebar,
                text=f"  {texto_opcion}",
                image=self.iconos.get(nombre_icono),
                fg_color=COLOR_TRANSPARENTE,
                hover_color=COLOR_AZUL_OSCURO_HOVER,
                anchor=ctk.W,
                height=50,  
                font=FUENTE_NORMAL,
                text_color=COLOR_TEXTO_CLARO,
                compound=ctk.LEFT,
                command=comando
            )
            boton.pack(fill=ctk.X, padx=10, pady=6)
            self.botones_sidebar[nombre_icono] = boton
                
        # Área de contenido principal
        self.contenido_principal = ctk.CTkFrame(
            self, 
            fg_color=COLOR_FONDO_FORMULARIOS, 
            corner_radius=0
        )
        self.contenido_principal.pack(side=ctk.LEFT, fill=ctk.BOTH, expand=True)
    
    def cargar_iconos(self):
        """Carga todos los iconos desde la carpeta 'iconos' usando la función utils.cargar_icono"""
        mapeo_iconos = {
            # Iconos principales
            "menu": ("menu_hamburguesa.png", 22, 22),
            "ventas": ("ventas.png", 25, 25),
            "inventario": ("inventario.png", 25, 25),
            "clientes": ("clientes.png", 25, 25),
            "proveedor": ("proveedor.png", 25, 25),
            "pedidos": ("pedidos.png", 25, 25),
            "gastos": ("gastos.png", 25, 25),  # Nuevo icono
            "estadisticas": ("estadisticas.png", 25, 25),
            "cerrar": ("cerrar_sesion.png", 22, 22),
            # Nuevos iconos
            "usuarios": ("usuarios.png", 22, 22),
            "configuracion": ("configuracion.png", 22, 22)
        }
        
        iconos = {}
        for nombre_icono, (nombre_archivo, ancho, alto) in mapeo_iconos.items():
            iconos[nombre_icono] = cargar_icono(nombre_archivo, ancho, alto)
        
        return iconos
    
    def establecer_boton_activo(self, nombre_boton):
        """Resalta visualmente el botón del menú activo"""
        # Restablecer todos los botones laterales
        self.boton_usuarios.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        self.boton_config.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        self.boton_cerrar.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        
        if self.boton_activo:
            # Restablecer el botón anterior del sidebar
            self.botones_sidebar[self.boton_activo].configure(
                fg_color=COLOR_TRANSPARENTE,
                hover_color=COLOR_AZUL_OSCURO_HOVER
            )
        
        # Establecer el nuevo botón activo
        self.boton_activo = nombre_boton
        self.botones_sidebar[nombre_boton].configure(
            fg_color=COLOR_AZUL_OSCURO_HOVER,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
    
    def verificar_permiso(self, modulo):
        """Verifica si el usuario actual tiene permiso para acceder al módulo"""
        if not self.controller.check_permission(modulo):
            messagebox.showerror(
                "Acceso denegado", 
                f"No tiene permisos para acceder al módulo de {modulo.capitalize()}"
            )
            return False
        return True
    
    def mostrar_gastos(self):
        """Muestra el módulo de gastos"""
        if not self.verificar_permiso("gastos"):
            return
            
        self.establecer_boton_activo("gastos")
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_gastos = Gastos(self.contenido_principal, self.controller)
        frame_gastos.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_gastos
        
        # Actualizar nombre de usuario si existe un label_usuario
        if hasattr(self.current_frame, 'label_usuario'):
            self.current_frame.label_usuario.configure(text=self.controller.get_current_username())
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_estadisticas(self):
        """Muestra el módulo de estadísticas"""
        if not self.verificar_permiso("estadisticas"):
            return
            
        self.establecer_boton_activo("estadisticas")
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_estadisticas = Estadisticas(self.contenido_principal, self.controller)
        frame_estadisticas.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_estadisticas
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_inventario(self):
        """Muestra el módulo de inventario"""
        if not self.verificar_permiso("inventario"):
            return
            
        self.establecer_boton_activo("inventario")
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_inventario = Inventario(self.contenido_principal, self.controller)
        frame_inventario.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_inventario
        
        # Actualizar nombre de usuario si existe un label_usuario
        if hasattr(self.current_frame, 'label_usuario'):
            self.current_frame.label_usuario.configure(text=self.controller.get_current_username())
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_ventas(self):
        """Muestra el módulo de ventas"""
        # Si es administrador, mostrar ventas sin verificar permisos
        if self.controller.get_current_role() == 'Administrador':
            self.establecer_boton_activo("ventas")
            
            if self.current_frame:
                self.current_frame.destroy()
            
            frame_ventas = Ventas(self.contenido_principal, self.controller)
            frame_ventas.pack(fill=ctk.BOTH, expand=True)
            self.current_frame = frame_ventas
            
            # Actualizar nombre de usuario si existe un label_usuario
            if hasattr(self.current_frame, 'label_usuario'):
                self.current_frame.label_usuario.configure(text=self.controller.get_current_username())
            
            # Contraer el sidebar después de seleccionar
            if self.sidebar_visible:
                self.alternar_sidebar()
            return
        
        # Para otros roles, verificar permisos
        if not self.verificar_permiso("ventas"):
            return
        
        self.establecer_boton_activo("ventas")
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_ventas = Ventas(self.contenido_principal, self.controller)
        frame_ventas.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_ventas
        
        # Actualizar nombre de usuario si existe un label_usuario
        if hasattr(self.current_frame, 'label_usuario'):
            self.current_frame.label_usuario.configure(text=self.controller.get_current_username())
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_clientes(self):
        """Muestra el módulo de clientes"""
        if not self.verificar_permiso("clientes"):
            return
            
        self.establecer_boton_activo("clientes")
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_clientes = Clientes(self.contenido_principal, self.controller)
        frame_clientes.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_clientes
        
        # Actualizar nombre de usuario si existe un label_usuario
        if hasattr(self.current_frame, 'label_usuario'):
            self.current_frame.label_usuario.configure(text=self.controller.get_current_username())
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_proveedor(self):
        """Muestra el módulo de proveedor"""
        if not self.verificar_permiso("proveedor"):
            return
            
        self.establecer_boton_activo("proveedor")
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_proveedor = Proveedor(self.contenido_principal, self.controller)
        frame_proveedor.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_proveedor
        
        # Actualizar nombre de usuario si existe un label_usuario
        if hasattr(self.current_frame, 'label_usuario'):
            self.current_frame.label_usuario.configure(text=self.controller.get_current_username())
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_pedidos(self):
        """Muestra el módulo de pedidos"""
        if not self.verificar_permiso("pedidos"):
            return
            
        self.establecer_boton_activo("pedidos")
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_pedidos = Pedidos(self.contenido_principal, self.controller)
        frame_pedidos.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_pedidos
        
        # Actualizar nombre de usuario si existe un label_usuario
        if hasattr(self.current_frame, 'label_usuario'):
            self.current_frame.label_usuario.configure(text=self.controller.get_current_username())
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_usuarios(self):
        """Muestra el módulo de usuarios"""
        if not self.verificar_permiso("usuarios"):
            return
            
        # Restablecer todos los botones laterales
        self.boton_usuarios.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        self.boton_config.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        self.boton_cerrar.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        
        if self.boton_activo:
            # Restablecer el botón anterior del sidebar si existe
            self.botones_sidebar[self.boton_activo].configure(
                fg_color=COLOR_TRANSPARENTE,
                hover_color=COLOR_AZUL_OSCURO_HOVER
            )
            self.boton_activo = None
        
        # Resaltar botón de usuario
        self.boton_usuarios.configure(
            fg_color=COLOR_AZUL_OSCURO_HOVER,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_usuarios = Usuarios(self.contenido_principal, self.controller)
        frame_usuarios.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_usuarios
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def mostrar_configuracion(self):
        """Muestra el módulo de configuración"""
        if not self.verificar_permiso("configuracion"):
            return
            
        # Restablecer todos los botones laterales
        self.boton_usuarios.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        self.boton_config.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        self.boton_cerrar.configure(
            fg_color=COLOR_TRANSPARENTE,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        
        if self.boton_activo:
            # Restablecer el botón anterior del sidebar si existe
            self.botones_sidebar[self.boton_activo].configure(
                fg_color=COLOR_TRANSPARENTE,
                hover_color=COLOR_AZUL_OSCURO_HOVER
            )
            self.boton_activo = None
        
        # Resaltar botón de configuración
        self.boton_config.configure(
            fg_color=COLOR_AZUL_OSCURO_HOVER,
            hover_color=COLOR_AZUL_OSCURO_HOVER
        )
        
        if self.current_frame:
            self.current_frame.destroy()
        
        frame_configuracion = Configuracion(self.contenido_principal, self.controller)
        frame_configuracion.pack(fill=ctk.BOTH, expand=True)
        self.current_frame = frame_configuracion
        
        # Contraer el sidebar después de seleccionar
        if self.sidebar_visible:
            self.alternar_sidebar()
    
    def alternar_sidebar(self):
        """Alterna la visibilidad del sidebar"""
        if self.sidebar_visible:
            # Ocultar sidebar
            self.sidebar.pack_forget()
            self.sidebar_visible = False
        else:
            # Mostrar sidebar
            self.sidebar.pack(side=ctk.LEFT, fill=ctk.Y, after=self.contenedor_izquierdo)
            self.sidebar_visible = True
    
    def mostrar_ventana_inicial(self):
        """Muestra la ventana inicial según el rol del usuario"""
        rol_usuario = self.controller.get_current_role()
        
        if rol_usuario == 'Administrador':
            # Para el administrador, siempre mostrar ventas (sin verificar permisos)
            self.mostrar_ventas()
        else:
            # Para otros roles (incluyendo vendedor), buscar el primer módulo al que tiene acceso
            modulos_orden = ["ventas", "inventario", "clientes", "proveedor", "pedidos", "gastos", "estadisticas"]
            
            for modulo in modulos_orden:
                if self.controller.check_permission(modulo):
                    # Llamar al método correspondiente
                    getattr(self, f"mostrar_{modulo}")()
                    return
            
            # Si no tiene acceso a ningún módulo, mostrar pantalla vacía
            if self.current_frame:
                self.current_frame.destroy()
                self.current_frame = None

    def cerrar_sesion(self):
        """Cierra la sesión actual y redirige a la pantalla de login"""
        # Limpiar datos del usuario actual
        self.controller.usuario_actual = {
            'id': None,
            'username': None,
            'rol': None
        }
        # Redireccionar a la pantalla de login
        self.controller.show_frame("Login")
        
        # Reiniciar el formulario de login
        login_frame = self.controller.frames["Login"]
        login_frame.reiniciar_formulario()