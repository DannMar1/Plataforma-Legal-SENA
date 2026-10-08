# ================================================================
# ARCHIVO:  usuario.py
# FUNCIÓN:  Modelo de Usuario con validaciones y persistencia
# PROYECTO: PMV Plataforma Legal - SENA ADSO
# VERSIÓN:  2.1 (Refinado) [cite: 25, 27]
# ================================================================

# Importamos la librería "sqlite3" para poder trabajar
# con bases de datos SQLite desde Python.
# Esta librería permite:
    # - Crear conexiones con archivos .db
    # - Ejecutar consultas SQL
    # - Insertar, modificar y consultar datos
    # - Manejar errores relacionados con la base de datos
import sqlite3

# Importamos las funciones "generate_password_hash" y "check_password"
# desde el módulo de seguridad de Werkzeug.
# "generate_password_hash" convierte una contraseña en un hash seguro.
# "check_password_hash" compara una contraseña en texto plano
# contra un hash ya guardado, sin necesidad de revertir el cifrado.
from werkzeug.security import generate_password_hash, check_password_hash


# Definimoa la clase "Usuario".
# Una clase funciona como un molde oplantilla
# para crear objetos con caracteristicas y comportamientos similares.
# En este caso, la clase "Usuario" representa
# la información y funcionalidades de un usuario del sistema.
class Usuario:

    # Definimos el método especial "__init__".
    # Este método se ejecuta automáticamente
    # cada vez que se crea un nuevo objeto de la clase.
    # Su función principal es inicializar los atributos del usuario.
    def __init__(self):

        # "self" reprsenta el objeto actual que se está creando.
        # Guardamos el nombre completo del usuario.
        # Inicialmente se asigna una cadena vacía.
        self.nombre_completo = ""

        # Guardamos el identificador único del usuario.
        # Se inicializa en None porque este valor no lo asigna
        # el aprendiz - lo genera automáticamente la base de datos
        # (AUTOINCREMENT) y solo se conoce después de la consulta.
        self.id = None

        # Guardamos el correo elestrónico del usuario.
        # Este dato normalmente se utilizará para identificar al usuario en el sistema.
        self.correo_electronico = ""

        # Variable utilizada para confirmar
        # que el correo fue escrito correctamente.
        # El usuario deberá ingresar nuevamente el correo
        # y luego ambos valores serán comparados.
        self.confirmar_correo = ""

        # Almacenamos temporalmente la contraseña
        # escrita por el usuario.
        # Se llama "plana" porque aún no ha sido cifrada
        # o convertida en un hash de seguridad.
        # Después será transformada en una versión segura
        # antes de guardarse en la base de datos.
        self.contrasena_plana = ""

        # Varaible utilizada para confirmar
        # la contraseña ingresada por el usuario.
        # Esto ayuda a reducir errores de escritura durante el registro.
        self.confirmar_contrasena = ""

        # Guardamos el rol del usuario dentro del sistema.
        # El rol define los permisos y funciones
        # que tendrá el usuario, por ejemplo: ADMINISTRADOR, CLIENTE o EMPLEADO.
        self.rol = ""

        # Variable booleana que indica si el usuario
        # aceptó los terminos y condiciones.
        # "False" significa que aún no los ha aceptado.
        # Más aadelante cambiará a "True" cuando el usuario
        # marque la opción correspondiente.
        self.aceptacion_terminos = False

    # --------------------- SECCIÓN 2: VALIDACIONES DE INTEGRIDAD ------------------------

    # Explicación: Verificamos que los datos cumplan las reglas del negocio.
    
    # Definimos el método "validar_obligatoriedad".
    # Este método verifica que todos los campos
    # obligatorios del formulario hayan sido completados.
    # Si algún dato falta, la función devuelve:
        # - False: indicando que la validación falló.
        # - Un mensaje de alerta explicando el problema.
    def validar_obligatoriedad(self):

        # ".strip()" elimina espacios vacíos al incio y al final del texto.
        # Luego "len(...)" cuenta la cantidad de caracteres restantes.
        # Si el resultado es 0, significa que el usuario
        # no escribió ningún nombre válido.
        if len(self.nombre_completo.strip() ) == 0:

            # Retornamos:
                # - False : indicando que la validación falló.
                # - Un mensaje explicando el error encontrado.
            return False, "[ALERTA] Bloqueado: El nombre completo es obligatorio"

        # Verificamos que el correo electrónico no esté vacío.
        if len(self.correo_electronico.strip()) == 0:

            # Mostramos una alerta si el usuario no ingresó el correo electrónico.
            return False, "[ALERTA] Bloqueado: El correo electrónico es obligatorio"

        # Verificamos que el usuario haya escrito el correo de confirmación.
        if len(self.confirmar_correo.strip()) == 0:

            # Mostramos un mensaje indicando que debe confirmar el correo electrónico.
            return False, "[ALERTA] Bloqueado: Debe confirmar el correo electrónico"

        # Verificamos que la contraseña no esté vacía.
        if len(self.contrasena_plana.strip()) == 0:

            # Mostramos una alerta indicando que la contraseña es obligatoria.
            return False, "[ALERTA] Bloqueado: La contraseña es obligatoria"

        # Verificamos que el usuario haya confirmado la contraseña.
        if len(self.confirmar_contrasena.strip()) == 0:

            # Mostramos una alerta si no se confirmó la contraseña.
            return False, "[ALERTA] Bloqueado: Debe confirmar la contraseña"

        # Verificamos si el usuario aceptó
        # los términos y condiciones.
        # "not" significa "no".
        # Entonces:
            # - Si el valor es False : entra en la condición.
            # - Si es True : continúa normalmente.
        if not self.aceptacion_terminos:

            # Mostramos un mensaje indicando
            # que debe aceptar los términos antes de continuar.
            return False, "[ALERTA] Bloqueado: Debe aceptar los términos y condiciones"

        # Si todas las validaciones fueron correctas,
        # devolvemos:
            # - True : indicando que todo está válido.
            # - None : porque no existe ningún mensaje de error.
        return True, None

    # CONFIRMADO - NO REQUIERE MODIFICACIÓN
    # Definimos el método "validar_formato_correo".
    # Su función es verificar que el correo electrónico
    # tenga un formato básico válido.
    # En este caso, comprobamos que el texto contenga el símbolo "@".
    def validar_formato_correo(self):

        # Primero verificamos que el campo
        # "correo_electronico" tenga algún contenido.
        # Luego comprobamos que el símbolo "@"
        # esté presente dentro del correo.
            # "not in" significa: "no se encuentra dentro de".
        if self.correo_electronico and '@' not in self.correo_electronico:

            # Si el correo no contiene "@", devolvemos:
                # - False : indicando que la validación falló.
                # - Un mensaje explicando el error.
            return False, "[ALERTA] Bloqueado: Ingrese un correo electrónico válido"

        # Si el correo cumple la validación, devolvemos:
            # - True : indicando que el formato es válido.
            # - None : porque no existe ningún error.
        return True, None

    # Definimos el método "validar_coincidencia".
    # Su función es comprobar que los datos
    # ingresados dos veces por el usuario sean exactamente iguales.
    # Esto ayuda a evitar errores de escritura
    # en el correo electrónico y la contraseña.
    def validar_coincidencia(self):

        # Comparamos el correo principal
        # con el correo de confirmación.
        # "!=" significa "diferente de".
            # Si ambos textos no coinciden, la validación falla.
        if self.correo_electronico != self.confirmar_correo:

            # Retornamos:
                # - False : indicando que ocurrió un error.
                # - Un mensaje informando que los correos electrónicos no coinciden.
            return False, "[ALERTA] Bloqueado: Los correos electrónicos no coinciden"

        # Comparamos la contraseña original
        # con la contraseña de confirmación.
        # Si los textos son diferentes,
        # significa que el usuario cometió un error al escribirlas.
        if self.contrasena_plana != self.confirmar_contrasena:

            # Mostramos un mensaje indicando que las contraseñas no coinciden.
            return False, "[ALERTA] Bloqueado: Las contraseñas no coinciden"

        # Si ambas comparaciones fueron correctas,
        # devolvemos:
            # - True : indicando que los datos coinciden.
            # - None : porque no existe ningún error.
        return True, None

    # Definimos el método "validar_long_contrasena".
    # Su objetivo es verificar que la contraseña
    # tenga una longitud mínima segura.
    # Esto ayuda a mejorar la seguridad del sistema,
    # evitando contraseñas demasiado cortas y fáciles de adivinar.
    def validar_long_contrasena(self):

        # "len()" cuenta la cantidad de caracteres
        # que tiene la contraseña ingresada.
        # Si la longitud es menor a 8, la validación falla.
        if len(self.contrasena_plana) < 8:

            # Retornamos:
                # - False : indicando que la contraseña no cumple
                #   el requisito mínimo de seguridad.
                # - Un mensaje explicando el problema encontrado.
            return False, "[ALERTA] Bloqueado: La contraseña debe tener al menos 8 caracteres"

        # Si la contraseña tiene 8 o más caracteres,
        # devolvemos:
            # - True : indicando que la validación fue exitosa.
            # - None : porque no existe ningún error.
        return True, None

    # — SECCIÓN 3: INTERACCIÓN CON BASE DE DATOS ——————————

    # CONFIRMADO - NO REQUIERE MODIFICACIÓN
    # Definimos el método "validar_unicidad_correo".
    # Su función es verificar si el correo electrónico
    # ya se encuentra registrado en la base de datos.
    # Esto evita que existan usuarios duplicados con el mismo correo.
    def validar_unicidad_correo(self):

        # Importamos la función "obtener_conexion"
        # desde el módulo de conexión.
        # Esta función se encarga de crear
        # la conexión con la base de datos SQLite.
        # La importación se realiza dentro del método
        # para evitar problemas de importación circular.
        from database.conexion import obtener_conexion

        # Creamos una conexión activa con la base de datos.
        conexion = obtener_conexion()

        # Inicializamos la variable "existe" en False.
        # Esto significa que, por defecto,
        # asumimos que el correo NO está registrado.
        # Más adelante cambiará a True
        # si encontramos el correo en la base de datos.
        existe = False

        # Iniciamos un bloque "try"
        # para ejecutar operaciones de base de datos
        # y poder manejar posibles errores.
        try:

            # Creamos un cursor.
            # El cursor es el objeto que permite
            # ejecutar instrucciones SQL dentro de la base de datos.
            # Si la conexión es el puente que te une a la base de datos, el cursor es el
            #  vehículo que viaja por ese puente para llevar y traer la información.
            cursor = conexion.cursor()

            # Ejecutamos una consulta SQL
            # para buscar un usuario con el mismo correo electrónico.
            # "SELECT id" busca únicamente el identificador del usuario.
            # El signo "?" funciona como un marcador de posición dentro de la consulta SQL.
            # En lugar de escribir directamente el valor del correo
            # dentro del texto SQL, lo enviamos por separado
            # como un parámetro seguro.
            # Python reemplaza automáticamente el "?"
            # por el valor de "self.correo_electronico" al ejecutar la consulta.
            # Esto es importante porque:
                # - Evita errores de escritura en consultas SQL.
                # - Protege la base de datos contra ataques de inyección SQL.
            cursor.execute('SELECT id FROM usuarios WHERE correo_electronico = ?', (self.correo_electronico,))

            # "fetchone()" obtiene el primer resultado encontrado de la consulta SQL.
            # Si no existe ningún registro, el resultado será None.
            resultado = cursor.fetchone()

            # Verificamos si la consulta encontró
            # algún usuario con ese correo.
            # Si "resultado" contiene información,
            # significa que el correo ya existe.
            if resultado:

                # Cambiamos la variable "existe" a True
                # para indicar que el correo ya está registrado.
                existe = True

        # Capturamos cualquier error relacionado
        # con SQLite para evitar que el programa falle.
        except sqlite3.Error as error_db:

            # Mostramos un mensaje de error en consola
            # si ocurre un problema durante la consulta SQL.
            # La "f" antes de las comillas indica que estamos usando una f-string
            # (cadena formateada de Python).
            # Esto permite insertar variables directamente
            # dentro del texto usando llaves { }.
            # En este caso:
                # "{error_db}" será reemplazado automáticamente por el detalle real del error ocurrido.
                # Ejemplo: Error al verificar correo: no such table: usuarios
            print(f'# Error al verificar correo: {error_db}')

        # El bloque "finally" se ejecuta siempre, exista o no un error.
        # Aquí cerramos la conexión con la base de datos para liberar recursos del sistema.
        finally:

            # Cerramos la conexión activa con la base de datos.
            conexion.close()

        # Devolvemos el valor de la variable "existe".
            # - True : el correo ya está registrado.
            # - False : el correo todavía no existe.
        return existe

    # Definimos el método "registrar_usuario".
    # Su función es guardar un nuevo usuario en la base de datos SQLite.
    # Aquí también se aplican medidas de seguridad, como el cifrado de la contraseña.
    def registrar_usuario(self):

        # Importamos la función "obtener_conexion"
        # para crear la conexión con la base de datos.
        # La importación se hace dentro del método para evitar importaciones circulares.
        from database.conexion import obtener_conexion

        # Convertimos la contraseña escrita por el usuario en un hash seguro.
        # Un hash es una versión cifrada e irreversible de la contraseña original
        # Esto protege la información del usuario, ya que nunca se guarda la contraseña real
        # en la base de datos.
        hash_seguro = generate_password_hash(self.contrasena_plana)

        # Convertimos el valor de aceptación de términos
        # a 1 (verdadero) para almacenarlo en SQLite.
        # En muchas bases de datos:
            # - 1 representa True
            # - 0 representa False
        self.aceptacion_terminos = 1

        # Creamos una conexión activa con la base de datos.
        conexion = obtener_conexion()

        # Inicializamos la variable "exito" en False.
        # Esto significa que, inicialmente, asumimos que el registro aún no fue exitoso.
        # Más adelante cambiará a True si el usuario se guarda correctamente.
        exito = False

        # Iniciamos un bloque "try" para manejar posibles errores
        # durante el proceso de inserción.
        try:

            # Creamos un cursor para ejecutar instrucciones SQL.
            cursor = conexion.cursor()

            # "cursor.execute()" se utiliza para enviar
            # instrucciones SQL a la base de datos.
            # En este caso estamos ejecutando una consulta
            # de tipo "INSERT INTO", cuya función es agregar un nuevo registro en la tabla "usuarios".

            # Escribimos la instrucción SQL entre comillas triples (''' ''').
            # Las comillas triples permiten escribir consultas largas
            # en varias líneas para que el código sea más organizado y fácil de leer.

            # "VALUES" indica los datos que serán almacenados en cada columna de la tabla.
            # Los signos "?" funcionan como marcadores de posición.
            # Python reemplazará automáticamente cada "?" por los valores enviados más abajo.
            # El valor 'ACTIVO' está escrito directamente,
            # por lo que todos los usuarios nuevos
            # se registrarán inicialmente con ese estado.

            # Aquí enviamos la información real que reemplazará cada marcador "?".
            # El orden de los datos debe coincidir exactamente
            # con el orden de las columnas y los signos "?".

            # Relación entre cada "?" y los datos enviados:
                # Primer  ? : self.nombre_completo
                # Segundo ? : self.correo_electronico
                # Tercer  ? : hash_seguro
                # Cuarto  ? : self.rol
                # Quinto  ? : self.aceptacion_terminos
            # Esto permite insertar los datos de manera segura
            # y organizada en la base de datos.
            cursor.execute('''
                INSERT INTO usuarios (nombre_completo, correo_electronico,
                contrasena_hash, rol, estado, aceptacion_terminos)
                VALUES (?, ?, ?, ?, 'ACTIVO', ?)''',
                (self.nombre_completo, self.correo_electronico, hash_seguro, self.rol, self.aceptacion_terminos))

            # Guardamos permanentemente los cambios
            # realizados en la base de datos.
            # Sin "commit()", el nuevo usuario no quedaría almacenado.
            conexion.commit()

            # Indicamos que el registro del usuario fue exitoso.
            exito = True

        # Capturamos cualquier error relacionado con SQLite durante el proceso de inserción.
        except sqlite3.Error as error_db:

            # Mostramos en consola el detalle del error ocurrido.
            # La f-string permite insertar automáticamente
            # el contenido de la variable "error_db" dentro del mensaje.
            print(f'# Error al insertar usuario: {error_db}')

            # El bloque "finally" se ejecuta siempre, ocurra o no un error.
            # Aquí cerramos la conexión para liberar recursos.
        finally:

            # Cerramos la conexión activa con la base de datos.
            conexion.close()

        # Devolvemos el valor de la variable "exito".
        # - True : el usuario fue registrado correctamente.
        # - False : ocurrió un error durante el registro.
        return exito

    # Definimos el método "validar_campos_ingreso".
    # Su función es verificar que el Cliente haya escrito
    # tanto el correo electrónico como la contraseña
    # antes de continuar con el proceso de inicio de sesión
    def validar_campos_ingreso(self):

        # Verificamos que el campo "correo_electronico" no esté vacio
        # "strip()" elimina espacios en blanco al inicio y al final,
        # para que un usuario no engañe la validación escribiendo solo espacios.
        if len(self.correo_electronico.strip()) == 0:

            # Si está vacío, devolvemos:
                # - False -> la validaación falló.
                # - Un mensaje explicando el error.
            return False, "[ALERTA] Bloqueado: El correo electrónico es obligatorio"

        # Verificamos que el campo "contrasena_plana" no esté vacío.
        if len(self.contrasena_plana.strip()) == 0:

            # Si está vacía, devolvemos el mismo tipo de respuesta.
            return False, "[ALERTA] Bloqueado: La contraseña es obligatoria"

        # Si ambos campos tienen contenido, devolvemos:
            # - True -> la validación fue exitosa.
            # - None -> no existe ningún mensaje de error.
        return True, None

    # Definimos el método "validar_contrasena".
    # Su función es comparar la contraseña que el cliente escribió
    # en el formulario contra el hash guardado en la base de datos.
    def validar_contrasena(self):

        # Importamos la función "obtener_conexion" dentro del método
        # para evitar problemas de importación circular.
        from database.conexion import obtener_conexion

        # Creamos una conexión activa con la base de datos.
        conexion = obtener_conexion()

        # Inicializamos la variable "coincide" en False.
        # Por defecto asumimos que la contraseña NO coincide.
        coincide = False

        # Iniciamos un bloque "try" para mejorar posibles errores.
        try:

            # Creamos un cursor para ejecutar instrucciones SQL.
            cursor = conexion.cursor()

            # Consultamos el hash guardado para el correo ingresado.
            cursor.execute('SELECT contrasena_hash FROM usuaeios WHERE correo_electronico = ?', 
                        (self.correo_electronico,))

            # Obtenemos el primer resultado de la consulta.
            resultado = cursor.fetchone()

            # Si se encontró un registro con ese correo...
            if resultado:

                # Extraemos el hash guardado del resultado
                hash_guardado = resultado['contrasena_hash']

                # "check_password_hash" compara el hash guardado
                # contra la contraseña en texto plano escrita por el cliente.
                # Nunca se descifra el hash: se vuelve a cifrar la contraseña
                # ingresada y se comparan ambos resultados.
                if check_password_hash(hash_guardado, self.contrasena_plana):

                    # Si coinciden, cambiamos la variable a True.
                    coincide = True

            # Capturamos cualquier error relacionado co SQLite.
        except sqlite3.Error as error_db:

            # Mostramos el detalle del error en consola.
            print(f'# Error al validar contraseña: {error_db}')

        # El bloque "finally" se ejecuta siempre, ocurra o no un error.
        finally:

            # Cerramos la conexión activa con la base de datos.
            conexion.close()

        # Devolvemos el valor de la variable "coincide".
        # - True -> la contraseña ingresada es correcta.
        # - False -> la contraseña ingresada es incorrecta.
        return coincide

    # Definimos el método "verificar_estado_cuenta".
    # Su función es consultar si la cuenta del cliente
    # se encuentra en estado "ACTIVO" en la base de datos.
    def verificar_estado_cuenta(self):

        # Importamos la función "obtener_conexion"
        from database.conexion import obtener_conexion

        # Creamos una conexión activa con la base de datos.
        conexion = obtener_conexion()

        # Inicializamos la variable activa en False.
        # Por defecto asumimos que la cuenta no está activa.
        activa = False

        # Iniciamos un bloque "try" para manejar posibles errores.
        try:

            # Creamos un cursor para ejecutar instrucciones SQL.
            cursor = conexion.cursor()

            # Consultamos el estado guardado para el correo ingresado.
            cursor.execute('SELECT estado FROM usuarios WHERE correo_electronico = ?', 
                        (self.correo_electronico,))

            # Obtenemos el primer resultado de la consulta.
            resultado = cursor.fetchone()

            # Si se encontró un registro y su estado es "ACTIVO"...
            if resultado and resultado['estado'] == 'ACTIVO':

                # Cambiamos la variable a True.
                activa = True

            # Capturamos cualquie error relacionado con SQLite.
        except sqlite3.Error as error_db:

            # Mostramos el detalle del error en consola.
            print(f'# Error al verificar estado de la cuenta: {error_db}')

        # El bloque "finally" se ejecuta siempre, ocurra o no un error.
        finally:

            # Cerramos la conexión activa con la base de datos.
            conexion.close()

        # Devolvemos el valor de la variable "activa".
            # - True -> la cuenta está activa y se puede acceder.
            # - False -> la cuenta está inactiva y se bloquea el acceso.
        return activa

    # Definimos el método "cargar_perfil".
    # Su función es consultar la base de datos y cargar en el
    # objeto los datos que el Controladdor necesita para crear
    # la sesión: id, nombre_completo y rol.
    def cargar_perfil(self):

        # Importamos la función "obtener_conexion".
        from database.conexion import obtener_conexion

        # Creamos una conexión activa con la base de datos.
        conexion = obtener_conexion()

        # Iniciamos un bloque "try" para manejar posibles errores.
        try:

            # Creamos un cursor para ejecutar SQL.
            cursor = conexion.cursor()

            # Consultamos id, nombre_completo y rol para el
            # correo ingresado. En este punto del flujo del
            # Controlador, ya se confirmó que el correo existe,
            # la contraseña coincide y la cuenta está activa.
            cursor.execute(
                'SELECT id, nombre_completo, rol FROM usuarios WHERE correo_electronico=?', (self.correo_electronico,))

            # Obtenemos el resultado de la consulta.
            resultado = cursor.fetchone()

            # Si se encontró el registro, cargamos sus datos
            # directamente en los atributos del objeto.
            if resultado:
                self.id=resultado['id']
                self.nombre_completo=resultado['nombre_completo']
                self.rol=resultado['rol']

        # Capturamos cualquier error relacionado con SQLite.
        except sqlite3.Error as error_db:

            # Mostramos el detalle del error en consola.
            print('f Error al cargar el perfil: {error_db}')

        # El bloque "finally" se ejecuta siempre, ocurra o no un error.
        finally:

            # Cerramos la conexión activa con la base de datos.
            conexion.close()