# ==================================================
# Archivo: app.py
# Proyecto: Legalis
#Descripción: Punto de entrada de la aplicación Flask
#===================================================

# ==========================================================
# ARCHIVO:  app.py
# FUCNIÓN:  Importación de librerias base del framework
# ==========================================================

# Elemento: Librerias principlaes de Flask
# Función:
# - Flask: crea la aplicación web
# - render_template: rendereiza vistas HTML.
# - requst: captura datos enviados por el cliente.
# - redirect y url_for: gestionan redirecciones entre rutas.
# - flash: muestra mensajes temporales al usuario.
# - sesion: administra la sesión del usuario autenticado.
from flask import Flask,render_template, request, redirect, url_for, flash, session # type: ignore

# =====================================================
# IMPORTS - INCREMENTO: REGISTRAR CLIENTE
# =====================================================

# ELEMENTO: Configuración de Base de datos.
# Función: Importa las rutas necesarias para acceder a la base
# de datos y Schema SQL utilizado durante la 
# inicialización del sistema.
from database.config import RUTA_BD, RUTA_SCHEMA

# Elemento: inicializar_bd
# Función: Ejecuta la creación de la estructura inicial de la 
# base de datos a partir del esquema SQL definido por
# el sistema, garantizando la disponibilidad de las
# tablas requeridas para la operación de Legalis.
from database.conexion import inicializar_bd

# Elemento: Usuario
# Función: Importa la entidad de lógica de negocio responsable
# de encapsular los procesos relacionados con la gestión
# de usuarios, tales como registro, inicio de sesión,
# carga de información del perfil.
from logic.usuario import Usuario

# Elemento: app
# Función prncipal del framework Flask. 
# Representa la aplicación web Legalis y centraliza la configuración,
# definición de rutas, gestión de peticiones y ejecución del servidor web.
app = Flask(__name__)

# Elemento: secret key
# Función: Define la clave secreta utilizada por Flask para
# proteger la integridad de las sesiones de usuario,
# firmar cookies y garantizar la seguridad de los datos almacenados durante la navegación.
# Observación tecnica: En un entorno de producción, esta clave no deberia estar escrita
# directamente en el codigo fuente. Lo recomendable es almacenarla en variables de entorno o archivos de configuración protegidos.
app.secret_key = 'Legalis@SENA@2026#PMV'

# Elemento: Inicialización de la base de datos.
# Función: Al iniciar la aplicación, se crea un contexto de
#          Flask para ejecutar la configuración inicial de la
#          base de datos, garantizando la existencia de las
#          tablas y estructuras necesarias para la operación del sistema.
with app.app_context():
    inicializar_bd()

# ================================================
# RUTAS - INCREMENTO: REGISTRAR CLIENTE
# ================================================

# Elemento: Decorador de ruta Flasj
# Función:
# - '/registro: URL asociada al proceso de registro de usuarios.
# - "GET": Renderiza el formulario de registro
# - "POST": Recibe, valida y procesa los datos enviados por el
#           usuario para crear una nueva cuenta en el sistema.
# - "@app.rote()": Vincula la función que sigue al endpoint
#                  correspondiente dentro de la aplicación Flask.
@app.route('/registro', methods=['GET', 'POST'])

# "def": Palabra reservada de Python utilizada para definir una función.
# "registro": Nombre o identificador de la función.
#             Al estar asociada al decorador @app.route{'/registro'},
#             tambien corresponde al nombre del endpoint que flask
#             utiliza para identificar esta ruta.
# "()": Los parentesis que indican los parámetros de la función.
#       En este caso están vacios porque la función no recibe
#       argumentos directamente desde la URL.
# ":" (dos puntos): Indica el incio dle bloque de instrucciones
#                   pertenecientes a la función.
# La instrucción define la función "registro", que contiene la
# logica encargada de procesar las solicitudes realizadas sobre
# la ruta "'/registro'".
def registro():

    # "requst": Objeto flask que contiene la información de la
    # Solicitud "HTTP" enviada por el cliente.
    # "metohd": Atributo del objeto "Requst" que indica el metodo HTTP
    # utilizado para realizar la petición ("GET, "POST, "PUT", "DELETE", etc).
    # "GET": Método HTTP utilizado para solicitar recursos o paginas
    # al servidor sin enviar información para su procesamiento.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición HTTP de tipo GET para ejecutar la logica
    # asociada a la visualización incial de la pagina o formulario.
    if request.method == 'GET':
        return render_template('registro.html')

    # "request": Objeto de flask que encapsula toda la infromación
    # asociada a la solicitud HTTP recibida por el servidor.
    # "method": Atributo que identifica el metodo "HTTP" utilizado
    # por el cliente para realizar la petición.
    # "POST": Método "HTTP" empleado para datos al servidor
    # con el proposito de ser procesados o almacedos.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición "HTTP"de tipo POST, lo que inidica que el usuaro
    # ha enviado información desde un formulario u otro de captura de datos.
    if request.method =='POST':

        # "Usuario": Clase importante desde el modulo logic.usuario que
        #            represents el modelo de usuario dentro del sistema.
        # "()": Constructor de la clase Usuario utilizado para crear una nueva isntacia de la clase.
        # "usuario": Variable que almacena la referencia al objeto Usuario creado en memoria.
        # La instrucción instancia la clase Usuario, inicializa sus atributos definidos en "_init_()"
        # y permite utilizar sus métodos y propiedades durante el proceso de regisrto.
        usuario = Usuario()

        # usuario: Objeto instanciado de la clase Usuario que almacena
        # y gestona la infromación relacionada con el ususario.
        # "nombre_completo": Atributo del objeto Usuario destinado a 
        # almacenar el nombre completo del usuario.
        # "request.from": Colección de datos enviados mediante un formulario
        # HTML utilizando en metodo "HTTP POST".
        # get(): Método que recupera el valor asociado a una clave dentro
        # del formulario. Si la clave no existe, retorna el valor
        # por defecto especificado como segundo parámetro.
        # "('nombre_completo' , ''): Busca el campo 'nombre_completo' dentro de los datos
        # enviados por el formulario. Si el campo no existe, retorna una cadena
        # vacia ('') para evitar errores durante el procesamiento.
        # strip: Método de caden que elimina espacios en blnco al
        # incio y al final del texto.
        # upper(): Método de cadena que convierte todos os caracteres alfabeticos a mayúsculas.
        # La instrucción obtiene el nombre completo enviado desde el
        # formulario, elimina espacios inncesarios, lo convierte a
        # mayúsculas y lo asigna al atributo no,bre_completa del usuario.
        usuario.nombre_completo = request.form.get('nombre_completo', '').strip().upper()
        usuario.correo_electronico = request.form.get('correo_electronico', '').strip().upper()
        usuario.confirmar_correo = request.form.get('confirmar_correo', '').strip().upper()
        usuario.contrasena_plana = request.form.get('contrasena', '')
        usuario.confirmar_contrasena = request.form.get('confirmar_contrasena', '')
        usuario.rol = "CLIENTE"

        # Se mantiene su logica principal que a´provecha el 'on' / None de HTML.
        usuario.aceptacion_terminos = request.form.get('aceptacion_terminos')

        # usuario: Instancia de la clase Usuario que contiene los datos
        #          capturados desde el formulario de registro.
        # validar_obligatoriedad(): Método que verifica que los campos
        #                           obligatorios del objeto Usuario contengan información
        #                           valida y no se encuentren vacios.
        # obligatorio: Variable que recbe el resultado de la validación.
        #              generalmente contiene un valor booleando:
        # vacio: Variable que recibe el mensaje asociado al resultado de
        #        la validación, normalmente indicando que campo obligatorio
        #        no cumple la condición requerida.
        # La instrucción ejecuta la validación de obligatoriedad y almacena
        # el resultado y el mensaje retornados por el método.
        obligatorio, vacio = usuario.validar_obligatoriedad()

        # not: Operador logico de negación que invierte el valor de una
        #      expreción booleana, Convierte true en flase y false en true.
        # Obligatorio: Variable booleana que contiene el resultado de la
        #              validación de obligatoriedad realizada previamente.
        # La instrucción verifica si la validación de campos obligatorios
        # ha fallado. Si obligatorio es false,  condición se evalua
        # como true y se ejecuta el bloque condicional.
        if not obligatorio:

            # "flash()": función de flask que almacena mensajes temporales
            # en la sesión para ser mostrados al usuario en la siguiente respuesta HTTP
            # vacio: Variable  que contiene el mensaje generado por el proceso de validación.
            # "excepción": categoria o tipo del mensaje flash utilizada por la interfaz
            # para aplicar formato vidual o comportamiento especifico.
            # La instrucción registra un mensaje temporal de error para
            # informar al usuario el resultado de la validación.
            flash(vacio, 'excepcion')

            # "return": Palabra reservada de python utilizada para finalizar
            #           la ejecución de la función actual y devolver un valor
            #           o una respuesta al codigo que realizo la llamada.
            # "redirect()": Función de flask que genera una respuesta HTTP de 
            #               redirección para enviar al navegador hacia otra URL.
            # "url_for()": Función de flask que genera dinamicamente la URL
            #              correspondient a un endpoint registrado.
            # "'registro'": Nombre del endpoint asociado a la función "registro()".
            # La instrucción genera la URL del endpoint "'registro'", crea una
            # respuesta de redirección HTTP y la devuelve al nacegador.
            # Como resultado, el usuario es enviado nuevamente a la ruta "'registro'"
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #          capturados desde el formulario de registro.
        # "validar_formato_correo()" Método de la clase Usuario que verifica
        #                            si el correo electronico cumple el formato basico
        #                            requerido por el sistema. En la implementación actual.
        #                            comprueba la presencia del caracter "@"
        # formato: Variable que recibe el resultado booleano retornado por el método.
        #          - True: El formato del correo es valido.
        #          - False: El formato del correo no es valido.
        # "no_valido": Variable que recibe el segundo valor retornado por el método
        #              - None: cuando la validación es correcta.
        #              - Mensaje de error: cuando la validación falla.
        # "formato, no valido": Utilizan asignación multiple para
        #                       desempaquetar los dos valores retornados por validar_formato_correo().
        # La instrucción ejecuta la validación del formato del correo y
        # almacena por separado el resultado de la validación y el mensaje correspondiente.
        formato, no_valido = usuario.validar_formato_correo()

        # not: operador logico de negación que invierte un valor booleano.
        # formato: Variable que contiene el resultado de la validación.
        # La introducción verifica si el resultado de la validación en false.
        # Si formto es false, "not formato" se evalua como true y se ejecuta el bloque condicional.
        if not formato:

            # flash(): Función de flask que almacena temporalmente un
            #          mensaje en la sesión para ser recuperado posteriormente por la plantilla.
            # "no_valido": Variable que contiene el emnsaje de error retornado
            #              por "validar_formato_correo()".
            # "'excepcion'": Categoria asignada al mensaje flash para
            #                identificarlo como una notificación de error.
            # La instrucción almacena temporalmene el mensaje de validación
            # para mostrarlo al usuario en la intefaz.
            flash(no_valido, 'excepcion')

            # flash(): funcion de flask que almacena temporalmente un
            #          mensaje en la sesión para ser recuperado posteriormente por la plantilla.
            # "no_valido": variable que contiene el mensaje d error retornado
            #              por "validar_formato_correo()".
            # "'excepcion'": categoria asignada al mensaje flash para
            #                identificarlo como una notificación de error.
            # La instrucción almacena temporalmente el mensaje de validación
            # para mostrarlo al usuario en la interfaz.
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #          capturados desde el formulario de registro.
        # "validar_coincidencias()": Método de la clase Uusuario que compara
        #                            el correo electronico con su confirmación y contraseña
        #                            con su respectiva confirmación.
        # coincidencia: Variable que recibe el resultado booleano retornado
        #               por el método.
        #               - True: Los valores comparados coinciden.
        #               . False: Al menos uno de los valores no coincide.
        # "no_coinciden": Variable que recibe el segundo valor retornado
        #                 por el método.
        #                - None: cuando las comparaciones son correctas
        #                - Mensaje de error: cuando existe una diferencia.
        # "coincidencia, no_coinciden": Utilizan asigaación multiple para
        #                               desempaquetar los 2 valores retornados por el método.
        # La instrucción ejecuta la validación de coincidencia y almacena
        # por separado el resultado de la comparación y el mensaje asociado.
        coincidencia, no_coinciden = usuario.validar_coincidencia()

        # not: operador logico de negación que invierte el valor booleano
        #      de la expresión evaluada.
        # coincidencia: Variable que contiene el resultado de la validación.
        # La instrucción verifica si la comparación falló. Si la coincidencia
        # es false, "not coincidencia" se evalua como true y se ejecuta el bloque condicional.
        if not coincidencia:

            # "flash()": Función de flask que almacena temporalmente un
            #            mensaje en la sesión para recuperarlo posteriormente.
            # "no coinciden": Variable que contiene el mensaje retornado por
            #                 validar_coincidencia() cuando existe una diferencia.
            # "'excepcion'": Categoria asignada al mensaje flash para
            #                identificarlo como una notificación de error.
            # La instrucción almacena remporalmente el mensaje de validación
            # para que pueda ser mostrado al usuario.
            flash(no_coinciden, 'expcepcion')

            # "redirect()": Funcion flask que genera una respuesta HTTP
            #               de redirección hacia otra ruta.
            # "url_for()": Función que genera dinamicamente la URL asociada
            #              al endpoint indicado.
            # "'registro'" Nombre del endpoint correspondiente a la "registro()".
            # "return": finaliza la ejecución de la función actual y devuelve
            #           la respuesta de redirección.
            # La instrucción redirige añ usuario nuevamente al formulario
            # de registro para corregir los datos que no coinciden.
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        #          capturados desde el formulario de registro.
        # "validar_long_contrasena()": Método de la clase Usuario que verifica
        #                              la longitud de la contraseña almacenada en contrasena_plana.
        #                              La validación comprueba que tenga 8 caracteres al menos
        # Longitud: Variable que recibe el primer valor retornado pr el método.
        #           - True: La contraseña cumple la longitud minima.
        #           - False: Lc contraseña tiene menos de 8 caracteres.
        # muy_corta: Variable que recibe el segundo valor retornado por el metodo,
        #            - None: cuando la validacón es correcta.
        #            - Mensaje de error: cuando la contraseña no cumple la longitud minima.
        # Longitud, muy_corta: Utilizan asignación multiple para
        #                      desempaquetar los 2 valores retornados por el método.
        # La instrucción ejecuta la validación de longitud de la contraseña
        # y almacena por separado el resultado de la validación y el mensaje asociado.
        longitud, muy_corta = usuario.validar_long_contrasena()

        # not: operador logico de negación que invierte el valor booleano
        # Longitud: Variable que contiene el resultado de la validación.
        # La instrucción verifica si la contraseña NO cumple la longitud
        # minima requerida. Si la longitd es False, "not longitud" se evalúa
        # como True y se ejecuta el bloque condicional.
        if not longitud:

            # "flash()": Función de flask que almacena temporalmente un
            #            mensaje en la sesión para recuperarlo posteriormente.
            # muy_corta: Variable que contiene el mensaje de error retornado.
            #            por "validar_long_contrasena()".
            # "'excepción'": Categoria asignada al mensaje flash para
            #                identificarlo como una notificación de error.
            # L ainstrucción almacena temporalmente el mensaje generdo
            # por la validación para mostrarlo al usuario.
            flash(muy_corta, 'excepcion')

            # redirect(): Función flask que genera respuesta HTTP
            #             de rendimiento hacia otra ruta.
            # "url_for()": Función de flask que genera dinamicamente la URL
            #              correspondiente al endpoint indicando.
            # "'registro'": Nombre del endpoint asociado a la función registro().
            # "return": Finaliza la ejecución de la funci´´on actual y devuelve
            #           la respuesta de redirección.
            # La instrucción redirige nuevamente al formulario de registro
            # para que el usuario pueda corregir la contraseña.
            return redirect(url_for('registro'))

        # validar_unicidad_correo(): Método que ejecuta una consulta SQL
        # Sobre la tabla de usuarios para comporbar la existencia previa del
        # correo electronico registrado en el objeto Usuario.
        # existe: Variable booleana que almacen a el resultado retornado por el método.
        # La instrucción invoca el método de validación y almacena el
        # resultado de la consulta para su posterior evaluación en una estructura condicional.
        existe = usuario.validar_unicidad_correo()

        # if: Estructura condicional que ejecuta el bloque de codigo
        # unicamente cuando la expresión evaluada es True.
        # La instrucción verifica la creación de cuentas duplicadas.
        # existe: Varibale booleana que contiene el resultado de la
        #         validación de unicidad del correo electronico.
        #         True indica que el correo ya se encuentra registrado
        #         en la base de datos; False indica que está disponible.
        if existe:

            # flash(): función flask que almacena mensajes temporales
            #          en la función del usuario para ser mostrads en la siguiente propuesta HTTP
            # 'El correo electronico ya se encuentra registrado';
            # Mensaje informativo que será presentado al usuario.
            # 'excepcion': Categoria asociada al mensaje flash, utilizada
            # por la interfaz para aplicar estilos visuales o identificar el tipo de notificación.
            # La instrucción registra un mensaje de alerta indicando que
            # el correo electronico ya será registrado en el sistema.
            flash('El correo electronico ya se encuentra registrado, ingrese uno diferente', 'excepcion')

            # redirect(): Función que genera una respuesta HTTP de
            #             redirección hacia otra ruta de la aplicación.
            # url_for(): Funcion que construye dinamicamente la URL de
            #            un endpoint registrado en Flask.
            # 'registro': Nombre del endpoint asociado al formulario de
            #             registro de usuarios.
            # return: Finaliza la ejecución de la función actual 
            #         devuelve la respuesta de redirección al cliente.
            # La instrucción redirige al usuario nuevamnete al formulario
            # de registro para que ingrese un correo diferente.
            return redirect(url_for('registro'))

        # else: bloque alternativo de una estructura condicional
        #       se ejecuta únicamente cuando la condición evaluada
        #       en el if anterior resulta False.
        # En este caso, significa que el correo electronico no existe
        # en la base de datos y el proceso de registro puede continuar.
        else:

            # usuario: Instancia de la clase Usuario que contiene los datos
            #          validados del formulario.
            # registrar_usuario()"": Método que inserta un nuevo registro
            #                        en la tabla usuarios de la base de datos,
            #                        El método retorna:
            #                        - True: registro existoso
            #                        - False: error durante la inserción
            # exito: Variable booleana que almacena el resultado del
            # usuario y almacena el resultado de la operación.
            exito = usuario.registrar_usuario()

            # not: operador logico de negación que invierte el valor booleano
            # exito: Variable que contiene el resultado retornado
            #        por registrar_usuario().
            # La instrucción verifica si ocurrio un errpr durante
            # el proceso de inserción en la base de datos.
            if not exito:

                # "flash()": Función de flask que almacena mensajes temporales
                #            en la sesión para mostrarlos en la siguiente respuesta HTTP.
                # "'Excepcion'": Categoria asociada al mensaje.
                # La instrucción registra una notificación de error
                # para infromar que el registro no puedo completarse.
                flash('Error de conexión con el servidor. Por favor intente mas tarde', 'excepcion')

                # "redirect()": Genera una respuesta HTTP de redirección.
                # "url_for()": Construye la URL asociada al endpoint indicado.
                # "'registro'": Endpoint correspondiente al formulario de registro.
                # "return": Finaliza la ejecución de la función actual y devuelve
                #           la respuesta de redirección al cliente.
                # La instrucción envia nuevamente al usuario a la pagina
                # de registro para interpretar el proceso mas tarde.
                return redirect(url_for('registro'))

            # else: Se ejecuta cuando el exito contiene el valor True.
            #       indicando que el usuario fue registrado correctamente
            #       en la base de datos.
            else:

                # flash(): almacena un mensaje temporal de confirmación.
                # 'exito': categoria utilizada para identificar mensajes
                #          de operación exitosa en la interfaz.
                # L a instrucción registra una notificación informando que
                # el usuario fue creado correctamente.
                flash("¡Registro exitoso! Ya puedes inciar sesión", 'exito')

                # render tempalte(): Función de flask que procesa una
                #                    platilla HTML y genera la respuesta
                #                    que será enviada al navegador.
                # "´registro".html'": Archivo de plantilla ubicado en el
                #                     directorio templates.
                # "return": Finaliza la ejecución de la función y devuelve
                #           el contenido HTML generado.
                # La instrucción renderiza nuavmente la vista de registro
                # para mostrar el mensaje de confirmación al usuario.
                return render_template('registro.html')
            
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

@app.route('/recuperar')
def recuperar():
    return render_template('base.html')

@app.route('/ingreso')
def ingreso():
    return render_template('ingreso.html')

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