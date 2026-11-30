-- ===========================================================
-- ARCHIVO:     schema.sql
-- FUNCIÓN:     Script de creación de la tabla de usuarios
-- PROYECTO:    PMV Plataforma Legal - SENA ADSO
-- VERSION:     1.0
-- ===========================================================

--
-- Elemento: Sentencia de creación de tabla "usuarios"
--
-- Comentario Técnico:
    -- Intrucción que crea la tabla "usuarios" en la base de datos.
    -- Si la tabla ya existe, no la vuelve a crear (evita  errores).
--
-- Función Técnica:
    -- Define una arquitectura para guardar información de usuarios.
    -- Verifica si la tabla existe antes de crearla
--
-- Rol arquitectónico:
    -- Base de almacenamiento de datos de usuarios dentro del sistema.
--
-- Diccionario:
    -- - CREATE TABLE: comando para crear una tabla
    -- - IF NOT EXISTS: evita crear la tabla si ya está creada
    -- - usuarios: nombre de la tabla donde se guardan los datos
--
CREATE TABLE IF NOT EXISTS usuarios (

    --
    -- Elemento: Campo "id" de la tabla usuarios
    --
    -- Comentario Técnico:
        -- Columna que identifica de forma única a cada usuario.
        -- Su valor se genera automáticamente y aumenta con cada nuevo registro.
    --
    -- Función Técnica:
        -- Asignar un identificador único a cada registro.
        -- Evitar duplicados y permitir búsquedas precisas.
    --
    -- Rol arquitectónico: Clave principal de la tabla (identificador único del sistema).
    --
    -- Diccionario:
        -- - INTEGER: tipo de dato numérico
        -- - PRIMARY KEY: indica que es el identificador único
        -- - AUTOINCREMENT: genera automáticamente el siguiente número
    --
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    --
    -- Elemento: Campo "nombre_completo" de la tabla usuarios
    --
    -- Comentario Técnico:
        -- Columna que almacena el nombre completo del usuario en formato texto.
        -- Es un campo obligatorio, no puede quedar vacío.
    --
    -- Función Técnica: Guardar el nombre del usuario para su identificación dentro del
    -- sistema.
    --
    -- Rol arquitectónico: Dato básico de identificación del usuario.
    --
    -- Diccionario: 
        -- - TEXT: tipo de dato para texto.
        -- - NOT NULL: obliga a que el campo tenga un valoe
    --
    nombre_completo TEXT NOT NULL,

    --
    -- Elemento: campo "correo_electronico" de la tabla usuarios
    --
    -- Comentario Técnico:
        -- Columna que almacena el correo electrónico del usuario en formato texto.
        -- Es obligaroio y no permite valores repetidos.
    --
    -- Función Técnica:
        -- Guardar el correo del usuario como dato de contacto y acceso.
        -- Evitar que existan usuarios con el mismo correo.
    --
    -- Rol arquitectónico: Identificador lógico del usuario dentro del sistema (login).
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - UNIQUE: no permite valores duplicados
    correo_electronico TEXT NOT NULL UNIQUE,

    --
    -- Elemento: Campo "contraseña_hash" de la tabla usuarios
    --
    -- Comentario Técnico:
        -- Columna que almacena la contraseña del usuario en formato cifrado (hash).
        -- Permitir validar el acceso sin guardar la contraseña original.
    --
    -- Función Técnica: 
        -- Guardar de forma segura la contraseña del usuario.
        -- Permitir validar el acceso sin guardar la contraseña original.
    --
    -- Rol arquitectónico: Mecanismo de autenticación del sistema.
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - hash: resultado  de transformar la contraseña en un valor irreconocible
    --
    contrasena_hash TEXT NOT NULL,

    --
    -- Elemento: Campo "rol" de la tabla usuarios
    --
    -- Comentario Técnico:
        -- Columna que indica el tipo de usuario dentro del sistema.
        -- Es obligatoria y, si no se especifica, toma por defecto el valor "Cliente".
    --
    -- Función Técnica: Definir qué tipo  de usuario  es y qué puede hacer dentro del sistema.
    --
    -- Rol arquitectónico: Control de acceso y permisos (define niveles dentro del sistema).
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - DEFAULT: asigna un valor automático si no se envia uno.
        -- - Cliente: rol básico por defecto
    --
    rol TEXT NOT NULL DEFAULT 'Cliente',

    --
    -- Elemento: Campo "estado" de la tabla usuarios
    -- 
    -- Comentario técnico: 
        -- Columna que indica la situación actual del usuario dentro del sistema.
        -- Es obligatoria y, por defecto, se asigna como "Activo".
    --
    -- Función técnica: Permitir activar o desactivar usuarios sin eliminarlos de la base datos.
    --
    -- Rol arquitectónico: Control dde disponibilidad del usuario en el sistema.
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - DEFAULT: asigna un valor automático si no se envia uno.
        -- - Activo: usuario habilitado para usar el sistema
    --
    estado TEXT NOT NULL DEFAULT 'Activo',

    --
    -- Elemento: 
    -- Campo "aceptacion_terminos" de la tabla usuarios
    --
    -- Comentario técnico:
        -- Columna que indica si el usuario aceptó los términos y condiciones.
        -- Se guarda como un valor numérico (0 = no, 1 = si).
        -- Es un campo obligatorio.
    --
    -- Función Técnica: Registrar si eñ usuario dio su aceptación antes de usar el sistema.
    --
    -- Rol arquitectónico: Control de cumplimiento (verifica que el usuario aceptó
    -- condiciones antes de acceder).
    --
    -- Diccionario:
        -- - TEXT: tipo de dato para texto
        -- - NOT NULL: obliga a que el campo tenga un valor
        -- - 0: no aceptó
        -- - 1: aceptó
    --
    aceptacion_terminos INTEGER NOT NULL

    --
    -- Elemento: Cierre de la sentencia de creación de tabla
    --
    -- Comentario Técnico: Indica el final de la definición de la tabla en la base de datos.
    --
    -- Función Técnica: Finalizar correctamente la instrucción CREATE TABLE para que sea 
    -- ejecutada sin errores.
    --
    -- Rol arquitectónico: Delimitador de la estructura de la tabla dentro del sistema.
    --
    -- Diccionario:
        -- - ): cierra la definición de columnas
        -- - ;: finaliza la instrucción SQL
    --
);
