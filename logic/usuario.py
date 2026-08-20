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
class Uusario:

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
        self.correo_electrónico = ""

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
        
