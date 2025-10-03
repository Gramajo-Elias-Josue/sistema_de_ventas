

############################################################################################
#Colores para el sidebar
# COLOR_AZUL_OSCURO = "#1E1E2E"
COLOR_AZUL_OSCURO = "#101828"
COLOR_AZUL_OSCURO_HOVER = "#4a4a6e"

# COLOR_FONDO_FORMULARIOS = "#CFCFCF"  # Gris Claro
COLOR_FONDO_FORMULARIOS = "#C0C0C0"  
COLOR_TEXTO_OSCURO = "black"
COLOR_TEXTO_CLARO = "white"
COLOR_TRANSPARENTE = "transparent"
COLOR_BORDE = "#645BA7"
COLOR_ERROR = "#E74C3C"

# Colores para botones
COLOR_AZUL_CLARO = "#4A7BD9"
COLOR_AZUL_CLARO_HOVER = "#5A8BEA"
COLOR_VERDE = "#27AE60"          
COLOR_VERDE_HOVER = "#2ECC71"    
COLOR_ROJO = "#E74C3C"          
COLOR_ROJO_HOVER = "#C0392B"

# Colores adicionales para nuevos botones
COLOR_AZUL = "#3498DB"         # Azul estándar
COLOR_AZUL_HOVER = "#2980B9"   # Azul hover
COLOR_AMARILLO = "#F1C40F"     # Amarillo estándar
COLOR_AMARILLO_HOVER = "#D4AC0D"  # Amarillo hover

#Fuentes
FUENTE_TITULO = ("Arial", 30, "bold")
FUENTE_SUBTITULO = ("Arial", 20, "bold")
FUENTE_NORMAL = ("Arial", 14)
FUENTE_NORMAL_BOLD = ("Arial", 14, "bold")
FUENTE_FECHA_HORA = ("Arial", 16, "bold")
FUENTE_TREVIEW = ('Arial', 10)
FUENTE_TREVIEW_HEADING = ('Arial', 10, 'bold')

# Colores para el treview
COLOR_TREVIEW_FONDO = "#FFFFFF"  # Fondo de la tabla
COLOR_TREVIEW_TEXTO = "#333333"  # Texto de la tabla
COLOR_TREVIEW_ENCABEZADO = "#F0F0F0"  # Fondo del encabezado de la tabla
COLOR_TREVIEW_SELECCION = "#4A7BD9"  # Color de selección en la tabla

# Colores para el módulo de estadísticas
COLOR_FONDO_SECUNDARIO = "#f5f7fa"

# Colores para reportes (base + hover)
COLOR_REPORTE_VENTAS = "#3a5f8a"
COLOR_REPORTE_VENTAS_HOVER = "#4e79a7"
COLOR_REPORTE_GANANCIAS = "#45853b"
COLOR_REPORTE_GANANCIAS_HOVER = "#59a14f"
COLOR_REPORTE_INVENTARIO = "#da7a1a"
COLOR_REPORTE_INVENTARIO_HOVER = "#f28e2b"
COLOR_REPORTE_COSTO_VENTAS = "#c94345"
COLOR_REPORTE_COSTO_VENTAS_HOVER = "#e15759"

# Colores para gráficos (base + hover)
COLOR_GRAFICO_VENTAS_MES = "#5c9d98"
COLOR_GRAFICO_VENTAS_MES_HOVER = "#76b7b2"
COLOR_GRAFICO_GANANCIAS_MES = "#d4b030"
COLOR_GRAFICO_GANANCIAS_MES_HOVER = "#edc948"
COLOR_GRAFICO_CATEGORIAS = "#966088"
COLOR_GRAFICO_CATEGORIAS_HOVER = "#af7aa1"
COLOR_GRAFICO_SUCURSAL = "#e6848e"
COLOR_GRAFICO_SUCURSAL_HOVER = "#ff9da7"


# Caracteres permitidos (ajusta según tus necesidades)
CARACTERES_PERMITIDOS_USER = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_.")
# Longitudes mínimas y máximas (ajustadas para el usuario admin)
LONGITUD_MIN_USER = 4
LONGITUD_MAX_USER = 20
LONGITUD_MIN_PASS = 6  # Cambiado de 8 a 4 para permitir "admin"
LONGITUD_MAX_PASS = 30

CODIGO_REGISTRO = "123456"  # Cambia esto en producción

# Mensajes para tooltips
TOOLTIP_USUARIO = (
    f"• Entre {LONGITUD_MIN_USER}-{LONGITUD_MAX_USER} caracteres\n"
    "• Letras, números, - _ .\n"
    "• No comenzar/terminar con .-_"
)

TOOLTIP_PASSWORD = (
    f"• Entre {LONGITUD_MIN_PASS}-{LONGITUD_MAX_PASS} caracteres\n"
    "• Al menos una mayúscula\n"
    "• Al menos una minúscula\n"
    "• Al menos un número"
)

TOOLTIP_CODIGO = "Código proporcionado por el administrador"