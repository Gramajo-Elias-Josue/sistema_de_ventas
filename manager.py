import sys
import customtkinter as ctk
from ventanas.login import Login
from ventanas.registrar import Registro
from container import Container
import os
import tkinter as tk
from tkinter import messagebox
from database import Database
from utils import centrar_ventana, configurar_icono_ventana

class Manager(ctk.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("Sistema de Ventas")
        self.geometry("1200x650+120+20")
        # self.resizable(0, 0)
        
        # Maximizar la ventana al iniciar
        self.after(100, lambda: self.state('zoomed'))

        # Inicialización de usuario actual
        self.usuario_actual = {
            'id': None,
            'username': None,
            'rol': None
        }
        
        # Configuración del icono
        configurar_icono_ventana(self)

        # Contenedor principal
        self.container = ctk.CTkFrame(self, fg_color="white")
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        
        # Frames disponibles
        for F in (Login, Registro, Container):
            frame = F(parent=self.container, controller=self)
            self.frames[F.__name__] = frame  # Usamos el nombre de la clase como clave
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.show_frame("Login")
        
        # Ya no necesitamos centrar la ventana si la maximizamos
        # self.after(100, lambda: self.center_window(self))

    def show_frame(self, contenedor):
        """Muestra el frame solicitado"""
        frame = self.frames[contenedor]
        frame.tkraise()
    
    def get_current_username(self):
        """Devuelve el nombre de usuario actual"""
        return self.usuario_actual.get('username', 'Desconocido')
    
    def get_current_role(self):
        """Devuelve el rol del usuario actual"""
        return self.usuario_actual.get('rol', 'Desconocido')
    
    def check_permission(self, modulo):
        """Verifica si el usuario actual tiene permiso para acceder a un módulo específico"""
        from database import Database
        
        # El administrador siempre tiene acceso a todo
        if self.usuario_actual.get('rol') == 'Administrador':
            return True
        
        # Verificar en la base de datos si el usuario tiene permiso para el módulo específico
        db = Database()
        conexion = db.connect()
        if conexion:
            try:
                cursor = conexion.cursor(dictionary=True)
                
                # Primero verificar si el usuario tiene permisos específicos asignados
                query_usuario = """
                SELECT COUNT(*) as tiene_permiso
                FROM permisos_usuario pu
                JOIN permisos p ON pu.id_permiso = p.id
                WHERE pu.id_usuario = %s AND p.modulo = %s
                """
                
                cursor.execute(query_usuario, (self.usuario_actual.get('id'), modulo))
                resultado_usuario = cursor.fetchone()
                
                # Si el usuario tiene permisos específicos, usar esos
                if resultado_usuario and resultado_usuario['tiene_permiso'] > 0:
                    return True
                
                # Si no tiene permisos específicos, verificar los permisos del rol
                query_rol = """
                SELECT COUNT(*) as tiene_permiso
                FROM permisos_rol pr
                JOIN roles r ON pr.id_rol = r.id
                JOIN permisos p ON pr.id_permiso = p.id
                WHERE r.nombre = %s AND p.modulo = %s
                """
                
                cursor.execute(query_rol, (self.usuario_actual.get('rol'), modulo))
                resultado_rol = cursor.fetchone()
                
                return resultado_rol and resultado_rol['tiene_permiso'] > 0
                
            except Exception as e:
                print(f"Error al verificar permisos: {e}")
                return False
            finally:
                db.close()
        
        return False

    def set_current_user(self, user_id, username, role, permissions=None):
        """Establece el usuario actualmente logueado y sus permisos"""
        self.usuario_actual['id'] = user_id
        self.usuario_actual['username'] = username
        self.usuario_actual['rol'] = role
        
        # Si no se proporcionan permisos, intentar cargarlos de la base de datos
        if permissions is None:
            self.usuario_actual['permissions'] = self.get_user_permissions(role)
        else:
            self.usuario_actual['permissions'] = permissions
    
    def clear_current_user(self):
        """Limpia los datos del usuario actual al cerrar sesión"""
        self.usuario_actual['id'] = None
        self.usuario_actual['username'] = None
        self.usuario_actual['rol'] = None
        self.usuario_actual['permissions'] = []
    
    def get_user_permissions(self, role_name):
        """Obtiene los permisos de un rol desde la base de datos"""
        permissions = []
        db = Database()
        connection = db.connect()
        
        if connection:
            try:
                cursor = connection.cursor(dictionary=True)
                
                # Consulta para obtener los módulos permitidos para el rol
                query = """
                SELECT modulo 
                FROM permisos 
                WHERE id_rol = (SELECT id FROM roles WHERE nombre = %s)
                """
                
                cursor.execute(query, (role_name,))
                
                for row in cursor.fetchall():
                    permissions.append(row['modulo'])
                    
            except Exception as e:
                messagebox.showerror("Error", f"Error al obtener permisos: {e}")
            finally:
                db.close()
                
        return permissions
    
    def has_permission(self, module_name):
        """Verifica si el usuario actual tiene permiso para acceder a un módulo específico"""
        # Si es administrador, tiene acceso a todo
        if self.usuario_actual.get('rol') == 'Administrador':
            return True
            
        # Si no, verificar en la lista de permisos
        return module_name.lower() in [p.lower() for p in self.usuario_actual.get('permissions', [])]
    
    def is_admin(self):
        """Verifica si el usuario actual es administrador"""
        return self.usuario_actual.get('rol') == 'Administrador'
    
    def center_window(self, window):
        """Centra una ventana en la pantalla utilizando la función de utils"""
        centrar_ventana(window)