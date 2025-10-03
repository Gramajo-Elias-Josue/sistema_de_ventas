import customtkinter as ctk
from PIL import Image
import os
import datetime
import sys
import tkinter as tk


def cargar_icono(nombre_icono, ancho=28, alto=28, ruta_iconos="iconos"):
    """
    Versión mejorada que también acepta números para cargar iconos de días
    Ejemplo: cargar_icono(15, 50, 50) cargará "15.png"
    """
    try:
        # Si recibe un número, lo convierte a string y añade .png
        if isinstance(nombre_icono, int):
            nombre_icono = f"{nombre_icono}.png"
            
        ruta_completa = os.path.join(ruta_iconos, nombre_icono)
        if os.path.exists(ruta_completa):
            img = Image.open(ruta_completa)
            img = img.resize((ancho, alto), Image.LANCZOS)
            return ctk.CTkImage(light_image=img, dark_image=img, size=(ancho, alto))
    except Exception as e:
        print(f"Error al cargar el icono {nombre_icono}: {e}")
    return None


def configurar_icono_ventana(ventana):
    """
    Configura el icono de una ventana (Tk, Toplevel o CustomTkinter)
    usando exclusivamente archivo .ico
    
    Args:
        ventana: Ventana a la que se le asignará el icono (instancia de Tk, Toplevel, CTk o CTkToplevel)
    """
    try:
        # Ruta al icono .ico
        icon_path = os.path.join("img", "logo.ico")
        
        if os.path.exists(icon_path):
            # Configuración específica para Windows (AppUserModelID)
            if sys.platform == "win32":
                try:
                    import ctypes
                    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("mycompany.myproduct.subproduct.version")
                except Exception as e:
                    print(f"Error al configurar AppUserModelID: {e}")
            
            # Para ventanas Toplevel o CTkToplevel
            if isinstance(ventana, tk.Toplevel) or isinstance(ventana, ctk.CTkToplevel):
                ventana.iconbitmap(icon_path)
            # Para ventanas Tk o CTk
            elif isinstance(ventana, tk.Tk) or isinstance(ventana, ctk.CTk):
                ventana.iconbitmap(icon_path)
            
        else:
            print(f"Archivo de icono no encontrado: {icon_path}")
            
    except Exception as e:
        print(f"Error al configurar el icono de la ventana: {e}")


def actualizar_hora_y_fecha(label_hora, label_fecha, icono_calendario=None):
    """
    Función reutilizable para actualizar hora, fecha e icono del día
    Args:
        label_hora: CTkLabel para mostrar la hora
        label_fecha: CTkLabel para mostrar la fecha
        icono_calendario: Opcional - CTkLabel para mostrar el icono del día
    """
    ahora = datetime.datetime.now()
    
    # Actualizar hora
    texto_hora = ahora.strftime("%H:%M:%S")
    label_hora.configure(text=texto_hora)
    
    # Actualizar fecha
    texto_fecha = ahora.strftime("%d-%m-%Y")
    label_fecha.configure(text=texto_fecha)
    
    # Actualizar icono del día si se proporcionó
    if icono_calendario is not None:
        dia_actual = ahora.day
        if not hasattr(actualizar_hora_y_fecha, 'ultimo_dia') or actualizar_hora_y_fecha.ultimo_dia != dia_actual:
            actualizar_hora_y_fecha.ultimo_dia = dia_actual
            # Obtenemos el tamaño actual de la imagen o usamos 40x40 como predeterminado
            current_image = icono_calendario.cget("image")
            size = (40, 40)  # Tamaño por defecto
            
            # Si hay una imagen actual, obtenemos su tamaño
            if current_image and hasattr(current_image, '_size'):
                size = current_image._size
            
            icono_dia = cargar_icono(dia_actual, *size)
            icono_calendario.configure(image=icono_dia)
    
    # Programar próxima actualización
    label_hora.after(1000, lambda: actualizar_hora_y_fecha(label_hora, label_fecha, icono_calendario))


def centrar_ventana(ventana):
    """
    Centra cualquier ventana (Tk, Toplevel o CustomTkinter) en la pantalla,
    independientemente de su tamaño o del tamaño del monitor.
    
    Args:
        ventana: Ventana a centrar (instancia de Tk, Toplevel, CTk o CTkToplevel)
    """
    # Actualizar la ventana para asegurar que sus dimensiones estén actualizadas
    ventana.update_idletasks()
    
    # Obtener dimensiones de la ventana
    ancho_ventana = ventana.winfo_width()
    alto_ventana = ventana.winfo_height()
    
    # Obtener dimensiones de la pantalla
    ancho_pantalla = ventana.winfo_screenwidth()
    alto_pantalla = ventana.winfo_screenheight()
    
    # Calcular posiciones x, y para centrar la ventana
    x = (ancho_pantalla // 2) - (ancho_ventana // 2)
    y = (alto_pantalla // 2) - (alto_ventana // 2)
    
    # Establecer la geometría de la ventana centrada
    ventana.geometry(f"{ancho_ventana}x{alto_ventana}+{x}+{y}")


