# =====================================================
# Archivo: app.py
# Proyecto: Legalis
# Descripción: Punto de entrada de la aplicación Flask.
# =====================================================

# Importa la clase Flask para crear la aplicación web y la función render_template para cargar y renderizar plantillas HTML con Jinja2.
# Permite inicializar la app y mostrar vistas HTML dinámicas dentro de las rutas del proyecto.
from flask import Flask,render_template # type: ignore

# Crea la instancia principal de la aplicación Flask, usando el nombre del módulo para ubicar recursos y plantillas correctamente.
# Inicializa el servidor web y configura el contexto de la aplicación para manejar rutas, vistas y archivos estáticos.
app = Flask(__name__)

# =====================================================
# RUTA: INICIO - INDEX
# =====================================================

# Define la ruta principal del sitio ("/") y la asocia a una función que atenderá las solicitudes HTTP de inicio.
# Indica que cuando un usuario accede a la URL raíz del proyecto, Flask ejecuta la función decorada para generar la respuesta correspondiente.
@app.route('/')

# Define la función controladora que gestiona la vista de inicio cuando se accede a la ruta principal del sitio.
# Actúa como controlador: recibe la petición del usuario desde la ruta / y retorna la respuesta que se mostrará en el navegador.
def inicio():

    """Ruta principal del sistema Legalis.
        Procesa y renderiza la plantilla index.html mediante Jinja2.
        Actúa como página de inicio (home) del sitio web Legalis y es la primera vista del usuario."""

    # Renderiza la plantilla index.html y la envía como respuesta al navegador para mostrar la página de inicio del sitio.
    # Carga el archivo HTML desde la carpeta templates, procesa sus bloques dinámicos con Jinja2 y devuelve la vista al cliente.
    return render_template('index.html')

# =====================================================
# RUTA: PREGUNTAS FRECUENTES
# =====================================================

# Elemento: Decorador de ruta de Flask (@app.route).
# Comentario Técnico: Registra un punto de acceso (endpoint) en la aplicación para la URL específica '/preguntas'.
# Función Técnica: Mapea la dirección que el usuario escribe en su navegador hacia una función lógica en el backend.
# DICCIONARIO: Decorador de Ruta | Es el "GPS" del servidor | La ruta debe coincidir exactamente con el atributo 'href' de tus enlaces en el HTML.
@app.route('/preguntas')

# Elemento: Definición de función de Python (View Function).
# Comentario Técnico: Declara el bloque de código encargado de procesar la solicitud cuando se accede a la ruta definida.
# Función Técnica: Actúa como el controlador que orquestará la respuesta que se le entregará al cliente.
# DICCIONARIO: Función de Vista | Es el motor lógico de la página | Se recomienda que el nombre de la función sea igual al nombre de la ruta para mayor claridad.
def preguntas():

    # Elemento: Sentencia de retorno con función de renderizado de plantillas.
    # Comentario Técnico: Invoca el motor Jinja2 para procesar y enviar el archivo HTML 'preguntas.html' al navegador.
    # Función Técnica: Conecta la lógica del servidor con la interfaz visual (frontend) para mostrar la página final al usuario.
    # DICCIONARIO: Renderizador | Transforma código estático en páginas dinámicas | El archivo mencionado DEBE existir dentro de la carpeta 'templates' del proyecto.
    return render_template('preguntas.html')

# =====================================================
# RUTA: QUIENES SOMOS (IDENTIDAD INSTITUCIONAL)
# =====================================================

# Elemento: Decorador de ruta en Flask.
# Comentario Técnico: Asocia la URL "/nosotros" con la función que se define inmediatamente después.
# Función Técnica: Permite que cuando un usuario escriba /nosotros en el navegador, el servidor ejecute una función específica.
# DICCIONARIO: @app.route | Decorador que registra una dirección web (URL) en la aplicación Flask | Siempre se coloca encima de la función que atenderá esa ruta.
@app.route('/nosotros')

# Elemento: Definición de función en Python.
# Comentario Técnico: Declara la función llamada "nosotros" que será ejecutada cuando el usuario visite la ruta asociada.
# Función Técnica: Contiene laa lógica que generará la respuesta del servidor para la página "Nosotros".
# DICCIONARIO: Función | Bloque de código reutilizable que se ejecuta cuando es llamado | En Flask representa una vista (view function).
def nosotros() :

    # Elemento: Función render_template de Flask.
    # Comentario Técnico: Carga el archivo "nosotros.html" desde la carpeta templates y lo envía al naveegador del usuario.
    # Función Técnica: Genera la página web que verá el visitante al entrar a la sección Nosotros.
    # DICCIONARIO: render_template | Función de Flask que convierte un archivo HTML en respuesta web | Permite mostrar páginas dinámicas.
    return render_template('nosotros.html')

# =====================================================
# RUTA: POLÍTICA DE PRIVACIDAD (LEGAL)
# =====================================================

# Elemento: Decorador de ruta par ala política de privacidad
# Comentario Técnico: Define la URL '/privacidad' que activará la función privacidad cuando un usuario acceda a esa dirección.
# Función Técnica: Permite asociar una ruta específica del sitio web con una función controladora dentro de la aplicación Flask.
# DICCIONARIO: 
    # @app.route()  | Decorador Flask | Asocia una URL con una función.
    # '/privacidad' | Ruta URL | Dirección a la que el usuario accede desde el navegador.
@app.route('/privacidad')

# Elemento: Función controladora de la vista de política de privacidad
# Comentario Técnico: Define la función que se ejecuta cuando el usuario accede a la ruta indicada.
# Función Técnica: Actúa como controlador en el patrón MVC (Modelo-Vista-Controlador), geestionando la solicitud y determinando qué respuesta devolver.
# DICCIONARIO: 
    # def        | Palabra reservada | Define una función en Python.
    # privacidad | Nombre de función | Identificador interno de la vista.
def privacidad():
    
    # Elemento: Renderización de plantillas HTML
    # Comentario Técnico: Devuelve al navegador el archivo 'privacidad.html' ubicado en la carpeta templates.
    # Función Técnica: Genera la respuesta HTTP mostrando una vista HTML al usuario.
    # DICCIONARIO: 
        # return            | Instrucción Python | Devuelve un valor
        # render_template   | Función Flask | Renderiza un archivo HTML desde la carpeta templates.
        # 'privacidad.html' | Plantilla HTML | Archivo que contiene el contenido de la página.
    return render_template('privacidad.html')

# ==============================================================
# RUTA: TÉRMINOS Y CONDICIONES (LEGAL)
# ==============================================================

"""
Elemento: Decorador de enrutamiento en Flask
Comentario Técnico: Asocia la URL '/terminos-y-condiciones' con la función inmediatamente
inferior en el archivo, permitiendo que el servidor responda a solicitudes HTTP
dirigidas a esa ruta específica.

Función Técnica: Registrar en el sistema de enrutamiento de Flask una nueva ruta accesible
mediante método GET (por defecto), habilitando la visualización de la 
página de Términos y Condiciones.

Rol Arquitectónico: Punto de entrada (endpoint) dentro de la capa de presentación web
(Controller Layer en patrón MVC ligerp de Flask).

Diccionario:
- @       | Símbolo de decorador | Modifica o amplia el comportamiento de una función.
- app     | Instancia Flask | Objeto principal de la aplicación web.
- route() | Método | Registra una URL dentro del sistema de enrutamiento. 
- '/terminos-y-condiciones' | Endpoint | Ruta pública accesible desde el navegador.
- GET     | Método HTTP implicito | Tipo de solicitud permitida por defecto.
"""
@app.route('/terminos-y-condiciones')

# Elemento: Función controladora (Endpoint Handler)
# Comentario Técnico: Maneja la solicitud HTTP para la ruta de términos y condiciones.
# Función Técnica: Retornar la vista HTML correspondiente al documento legal.
# Rol Arquitectónco: Controlador dentro del patrón MVC de Flask.
# Diccionario: 
    # - def: Palabra reservada para definir funciones.
    # - terminos: Nombre interno del endpoint.
    # - (): Indica que no recibe parámetros.
    # - ; : Inicia el bloque de código.
def terminos():
    """ 
    Elemento: Instrucción de retorno de vista (Renderización de plantilla)

    Comentario Técnico: Invoca el motor de plantillas Jinja2 integrado en Flask para generar
    dinámicamente el HTML basado en el archivo 'terminos.html'.

    Función Técnica: Construir la respuesta HTTP tipo text/html que será enviada al navegador del usuario.

    Rol Arquitectónico: Capa de Vista (View Layer) dentro del patrón MVC ligero implementado en Flask.

    Diccionario:
    - return            | Palabra reservada | Devuelve un valor como respuesta de la función.
    - render_template() | Función Flask | Procesa y renderiza una plantilla HTML.
    - 'terminos.html'   | Archivo de plantilla | Vista ubicada en el directorio templates/.
    - Jinja2            | Motor de plantillas | Sistema que permite insertar lógica en HTML.
    """
    return render_template('terminos.html')

# ==============================================================

# Elemento: Condicional de ejecución principal (Boilerplate).
# Comentario Técnico: Evalúa la variable especial '__name__' para determinar si el script se está ejecutando como el programa principal o si está siendo importado como un módulo.
# Función Técnica: Actúa como el interruptor de seguridad que autoriza el encendido del servidor Flask.
# DICCIONARIO: Punto de Entrada | Protege el código de ejecuciones accidentales en otros archivos | Es una convención obligatoria para scripts profesionales en Python.
if __name__ == '__main__':

    # Elemento: Método de ejecución de la instancia de la aplicación Flask.
    # Comentario Técnico: Inicia el servidor web de desarrollo local en la dirección predeterminada (usualmente localhost:5000) con el modo de depuración activo.
    # Función Técnica: Pone al sistema en estado de "escucha" para recibir peticiones y reinicia el servidor automáticamente cada vez que guardas un cambio.
    # DICCIONARIO: Arrancador de Aplicación | Permite probar la web en tiempo real y ver errores detallados en el navegador | El modo 'debug=True' debe ser desactivado estrictamente antes de desplegar la web a un servidor de producción.
    app.run(debug=True)