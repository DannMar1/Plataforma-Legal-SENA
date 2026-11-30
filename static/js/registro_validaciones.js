// ==================================================================================
// ARCHIVO:     registro_validaciones.js
// FUNCIÓN:     Validaciones del lado del cliente para el formulario
// PROYECTO:    PMV Plataforma Legal -SENA ADSO
// VERSIÓN:     2.0 (Optimizado y Fácil)
// ==================================================================================

// ------------------------ SECCIÓN 1: CONTROLADOR DE EVENTOS ------------------------

// document: Objeto global del navegador que representa el documento
//           HTML cargado en la página y proporciona métodos para 
//           acceder y manipular sus elementos.
// addEventListener(): Método del objeto dcument utilizado para
//                     registrar un controlador de eventos (event listener).
//                     Permite ejecutar una función cuando ocurre el 
//                     evento especificado.
// 'DOMContentLoaded': Evento que se dispara cuando el navegador ha
//                     terminado de analizar (parsear) el documento HTML
//                     y el DOM ya está construido, sin necesidad de
//                     esperar a que terminen de cargar imágenes,
//                     hojas de estilo u otros recursos externos.
// function(): Función anónima que se ejecutará automáticamente cuando
//             ocurra el evento 'DOMContentLoaded'.
// (): Indica que la función no recibe  parámetros directamente.
// La instrucción registra un evento para ejecutar la función únicamente
// cuando el DOM de la página haya sido completamente construido.
document.addEventListener('DOMContentLoaded', function() {

    // const: Palabra reservada de JavaScript utilizada para declarar
    // una variable cuyo valor no puede ser reasignado después de su inicialización.
    // formulario: Nombre de la constante que almacenará la referencia
    //             al elemento HTML correspondiente al formulario.
    // document: Objeto global del navegador que representa el documento
    //           HTML actual y permite acceder a sus elementos.
    // getElementById(): Método del objeto document que busca y devuelve
    // el elemento HTML cuyo atributo "id" coincide con el valor proporcionado.
    // 'formulario-registro': Cadena de texto que contiene el identificador
    // (id) del formulario que desea localizar.
    // La instrucción busca en el DOM el elemento cuyo id es
    // "formulario-registro" y almacena su referencia en ka constante "formulario".
    const formulario = document.getElementById('formulario-registro')

    // formulario: Referencia al elemento HTML del formulario obtenida
    //             previamente mediante document.getElementById().
    //
    // addEventListener(): Método de JavaScript que registra
    //                     controlador de eventos para ejecutar una
    //                     función cuando ocurre un evento específico.
    //
    // 'submit': Evento que se produce cuando el formulario intenta
    //           ser enviado, por ejemplo, al pulsar el botón "Registrarse".

    // function(evento): Función callback que será ejecutada cuando
    //                   ocurra el evento "submit".
    // evento: Parámetro que recibe el objeto Event  generado por el
    //         navegador y que contiene información sobre el evento.
    // La instrucción registra un controlador para interceptar el
    // envío dedl formulario y ejecutar primero las validaciones
    // definidas en JavaScript.
    formulario.addEventListener('submit', function(evento) {

        // evento: Objeto Event recibido por la función callback.
        // preventDefault(): Método del objeto Event que cancela el
        //                   comportamiento predeterminado asociado al evento.
        //
        // En un formulario HTML, el comportamiento predeterminado del
        // evento "submit" es evitar los datos al servidor y recargar o
        // cambiar la página.
        // La instrucción cancela temporalmente ese comportamiento para
        // permitir que JavaScript ejecute las validaciones antes de enviar los datos.
        evento.preventDefault();

        // limpiarErrores():    Función definida en el mismo archivo JavaScript.
        //                      Su función es eliminar los mensajes de error
        //                      y las clases visuales de error generadas
        //                      durante una validación anterior.
        // La instrucción ejecuta la limpieza de errores antes de iniciar
        // una nueva validación del formulario.
        limpiarErrores();

        // let: Palabra reservada de JavaScript utilizada para declarar
        //      una variable cuyo valor puede modificarse posteriormente.
        // esValido: Variable utilizada como indicador general del estado
        //           de validaciión del formulario.
        // true: Valor booleano que representa inicialmente un estado válido.
        // La inscripción inicializa el indicador suponiendo que el
        // formulario es válido hasta que alguna validación determine lo contrario.
        let esValido = true;

        // validarObligatorios(): Función que verifica que los campos
        //                        obligatorios contengan información.
        // !: Operador lógico NOT que invierte el valor booleano retornado.
        // Si la función retorna true, !true produce false.
        // Si retorna false, !false produce true.
        // esValido = false: Cambia el indicador general a inválido.
        // La instrucción ejecuta la validación de campos obligatorios
        // y marca el formulario como inválido si dicha validación falla.
        if(!validarObligatorios()) esValido = false;

        // validarFormatoCorreo(): Función que verificca que el correo
        //                         electrónico tenga un formato válido.
        // La instrucción ejecuta la validación del correo y establece
        // esValido en false si la validación no es superada.
        if (!validarFormatoCorreo()) esValido = false;

        // validarCoincidencias(): Función que compara el correo con su
        //                        confirmación y la contraseña con su confirmación.
        // La instrucción establece esvalido en false si alguna de las 
        // comparaciones falla.
        if (!validarCoincidencias()) esValido = false;

        // !validarSeguridadClave(): Función que verifica ek requisito
        //                               mínimo de longitud de la contraseña.
        // La instrucción establece esValido en false cuando la
        // contraseña no cumple dicha validación.
        if (!validarSeguridadClave()) esValido = false;

        // !validarTerminos(): Función que verifica si el usuario marcó
        //                     la casilla de aceptación de términos.
        // La instrucción establece esValido en false si los términos
        // no fueron aceptados.
        if (!validarTerminos()) esValido = false;

        // esValido: Variable booleana que contiene el resultado final
        //           de todas las validaciones ejecutadas anteriormente.
        // La condición verifica si el valor permanece en true.
        // Si alguna validación falló, esValido habrá cambiado a false
        // y este bloque no se ejecutará.
        if(esValido) {

            // formulario.submit(): Método del objeto HTMLFormElement
            //                      que envía manualmente el formulario.
            // A diferencia del evento "submit" capturado anteriormente,
            // esta llamada permite realizar el envío después de que
            // las validaciones JavaScript hayan sido superadas.
            // La instrucción envía finalmente los datos del formulario
            // hacia la ruta definida en su atributo "action".
            formulario.submit();
        }
    // Finaliza ls función callback asociada al evento "submit".
    });

    // --------------------- SECCIÓN 2: FUNCIONES DE LÓGICA (VALIDACIONES) ---------------------

    // function(): Palabra reservada de JavaScript utilizada para
    //             declarar una función.
    // validarObligatorios: Nombre de la función encargada de verificar 
    //                      que los campos definidos como obligatorios
    //                      contengan información.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función que realizará la validación
    // de los campos obligatorios del formulario.
    function validarObligatorios() {

        // let: Palabra reservada utilizada para declarar una variable
        //      cuyo valor puede modifcarse posteriormente.
        // ok: Variable booleana utilizada como indicador del resultado
        //     general de la validación.
        // true: Valor booleano que representa inicialmente una
        //       validación correcta.
        // La variable se inicializa en true y cambiará a false si
        // alguno de los campos obligatorios no cumple la validación.
        let ok = true;

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // campos: Constante que almacena un arreglo (Array) de cadenas
        //         de texto con los identificadores HTML  de los campos
        //         que serán sometidos a validación.
        // []: Sintaxis utilizada en JavaScript para crear un arreglo.
        // Cada cadena corresponde al atributo "id" de un elemento HTML.
        // La instrucción define la colección de campos que la función debe revisar.
        const campos = ['nombre_completo', 'correo_electronico', 'confirmar_correo', 'contrasena', 'confirmar_contrasena'];

        // forEach(): Método de los arreglos de JavaScript utilizado para
        //            recorrer cada elemento de la colección y ejecutar
        //            una función una vez por cada elemento.
        // id: Parámetro de la función flecha que recibe el valor del
        //     elemento actual del arreglo.
        // =>: Operador utlizado para definir una fucnión flecha
        //     (Arrow Function).
        // La instrucción recorre todos los identificadores almacenados
        // en el arreglo "campos" y ejecuta el bloque de código para
        // cada uno de ellos.
        campos.forEach(id => {

            // const: Declara una constante cuyo valor no puede reasignarse.
            // input: Variable que almacenará la referencia al elemento
            //        HTML correspondiente al identificador actual.
            // document.getElementById(): Método que busca en el DOM
            //                            un elemento cuyo atriuto "id"
            //                            coincida con el valor recibido.
            // id: Identificador del campo que se está procesando.
            // La instrucción obtiene del DOM del elemento HTML asociado
            // al campo actual y almacena su referencia "input".
            const input = document.getElementById(id);

            // if: Estructura condicional utilizada para ejecutar un bloque 
            //     cando una expresión booleana resulta verdadera.
            // value: Propiedad del elemento HTML utilizada para obtener
            //        el contenido actualmente introducido en el campo.
            // trim(): Método de las cadenas de JavaScript que elimina
            //         espacios en blanco al incio y al final del texto.
            // ===: Operador de comparación estricta. Compara valor y tipo.
            // "": Cadena vacía utilizada para representar ausencia de 
            //     contenido en el campo.
            // La instrucción verifica si el campo está vacío dedspués de
            // eliminar espacios en blanco al inicio y al final.
            if (input.value.trim() === "" ){

                // mostrarError(): Función definida en el mismo archivo
                //                 encargada de mostrar visualmente un
                //                 mensaje de error asociado al campo.
                // id: Identificador del campo que presentó el error.
                // "Este campo no puede quedar vacío": Mensaje que será 
                // mostrado al usuario.
                // La instrucción genera el mensaje de error en la
                // interfaz y aplica el estado visual correspondiente
                // al campo que está vacío.
                mostrarError(id, "Este campo no puede quedar vacío");

                // ok: Variable que almacena el estado general de la validación.
                // false: Valor booleano que indica que la validación no fue superada.
                // La instrucción cambia el indicador general a false
                // porque se encontró al menos un campo obligatorio vacío.
                ok = false;
            }
        });

        // return: Palabra reservada de JavaScript utilizada para 
        //         finalizar la ejecución de la función y devolver
        //         un valor al código que realizó la llamada.
        // ok: Contiene el resultado final de la validación.
        // La instrucción devuelve true cuando todos los campos
        // obligatorios contienen información y false cuando al menos
        // uno de ellos está vacío.
        return ok;
    }

    // Propósito: Validar que el correo tenga estructura de email (usuario@dominio.com)
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarFormatoCorreo: Nombre de la función encargada de
    //                       verificar que el correo electrónico
    //                       tenga una estructura válida.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función que realizará la validación
    // del formato del correo electrónico.
    function validarFormatoCorreo(){

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // correo: Constante que almacena la referencia al elemento HTML
        //         correspondiente al campo de correo electrónico.
        // document.getElementById(): Método del objeto document que 
        //                            busca en el DOM un elemento cuyo
        //                            atributo "id" coincida con el valor
        //                            proporcionado.
        // 'correo_electronico': Identificador HTML del campo que contiene
        //                       el correo electrónico.
        // La instrucción obtiene del DOM el elemento input correspondiente
        // al campo de correo y almacena su referencia en "correo".
        const correo = document.getElementById('correo_electronico');

        // Expresión regular: el "molde" que debe seguir un correo
        // const: Declara una constante
        // patron: Variable que almacena una expresión regular (RegExp).
        // /.../    : Sintaxis utilizada en JavaScript para definir una expresión regular.
        // ^        : Indica el inicio de la cadena.
        //[^\s@]+   : Exige uno o más caracteres que no sean espacios
        //            en blanco bi el carácter "@".
        // @        : Exige la presencia del caracter "@".
        // [^\s@]+  : Exige uno o más caracteres después del "@", evitando
        //            nuevamente espacios y otro "@".
        // \.       : Exige la prsencia de un punto literal ".".
        // [^\s@]+  : Exige uno o más caracteres después del punto.
        // $        : Indica el final ded la cadena.
        // La expresión regular define el patrón básico que debe cumplir
        // el texto para ser considerado un correo electrónico válido.
        const patron = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        // if: Estructura condicional que ejecuta un bloque cuando la
        //     expresión evaluada resulta verdadera.
        // correo.value: Propiedad que contiene el valor actualmente
        //               introducido en el campo HTML.
        // trim: Método de las cadenas de texto que elimina espacios
        //       en blanco al inicio y al final.
        // !==: Operador de comparación estricta que verifica que dos 
        //      valores no sean iguales.
        // "": Cadena vacía utilizada para representar ausencia de texto.
        // &&: Operador lógico AND. Requiere que ambas condiciones sean
        //     verdaderas para que el resultado completo sea true.
        // !: Operador lógico NOT que nvierte el resultado booleano.
        // patron.test(): Método de una expresión regular que comprueba
        //                si una cadena coincide con el patrón definido.
        // correo.value: Valor original del campo que será evaluado.
        // La condición comprueba dos situaciones:
            // 1. Que el campo no esté vacío.
            // 2. Que el valor ingresado no coincida con la expresión regular.
        // Si ambas condiciones son verdaderas, el correo se considera
        // inválido y se ejecuta el bloque condcional.
        if (correo.value.trim() !== "" && !patron.test(correo.value)) {

            // mostrarError(): Función definida en el mismo archivo
            //                 utilizada para mostrar visualmente un
            //                 mensaje asocaido al campo que presentó
            //                 la validación incorrecta.
            // 'correo_electronico': Identificador del campo HTML donde
            //                       se produjo el error.
            // "El correo no tiene un formato válido": Texto que será
            //                                         mostrado al usuario.
            // La instrucción envía a mostrarError() el identificador
            // del campo y el mensaje que debe presentarse.
            mostrarError('correo_electronico', "El correo no tiene un formato válido");
            return false;
        }

        // return: Palabra reservada de JavaScript que finaliza la
        //         ejecución de la función y devuelve un valor.
        // false: Valor booleano que indica que la validación falló.
        // La instrucción termina la función e informa al código que
        // la llamó que el correo no superó la validación.
        return true;
    }

    // Propósito: Asegurar que el usuario no se equivoque al repetir datos
    // function: Palabra reservada de JavaScript utilizada para
    //           declarar una función.
    // validarCoincidencias: Nombre de la función encargada de comrpobar
    //                       que los valores de confirmación coincidan
    //                       con los valores originales.
    // (): Indica que la función no recibe los parámetros directamente.
    // La instrucción define la función encargada de validar la
    // coincidencia entre el correo electrónico y su confirmación,
    // y entre la contraseña y su confirmación.
    function validarCoincidencias() {

        // let: Palabra reservada utilizada para declarar una variable
        //      cuyo valor puede modificarse posteriormente.
        // ok: Variable booleana utilizada para almacenar el resultado
        //     general de las validaciones realizadas por la función.
        // true: Valor inicial que indica que, hasta ese momento, no
        //       se ha detectado ninguna diferencia.
        let ok = true;

        // const: Palabra reservada utilizada para declarar una constante.
        // c1: Constante que almacena el valor actual del campo principal
        //     del correo electrónico.
        // document.getElementById(): Método que localiza en el DOM el
        //                            elemento cuyo id coincide con el valor indicado.
        // 'cooreo_electronico': Identificador del campo principal del correo.
        // value: Propiedad que contiene el valor ingresado actaulmente
        //        en el elemento HTML.
        // La instrucción obtiene el valor del correo electrónico principal.
        const c1 = document.getElementById('correo_electronico').value;

        // c2: Constante que almacena el valor actual del campo utilizado
        //     para confirmar el correco electrónico.
        // La instrucción obtiene el valor introducido en el segundo
        // campo de correo.
        const c2 = document.getElementById('confirmar_correo').value;

        // p1: Constante que almacena el valor actual del campo principal
        //     de contraseña.
        // La instrucción obtiene la contraseña introducida inicialmente.
        const p1 = document.getElementById('contrasena').value;

        // p2: Constante que almacena el valor actual del campo utilizado
        //     para confirmar la contraseña.
        // La instrucción obtiene la contraseña introducida en el campo
        // de confirmación.
        const p2 = document.getElementById('confirmar_contrasena').value;

        // if: Estructura condicional que ejecuta un bloque cuando la
        //     expresión evaluada resulta verdadera.
        // c2 !== "": Operador de comparación estricta que verifica que
        //            el campo de confirmación no esté vacío.
        // &&: Operador lógico AND  que exige que ambas condiciones sean verdaderas.
        // c1 === c2: Compara estrictamente el correo principal con el 
        //            correo de confirmación.
        // La condición verifica que exista un valor en el campo de
        // confirmación y que dicho valor sea diferente al correo principal.
        if (c2 !== "" && c1 !== c2) {

            // mostrarError(): Función definida en el mismo archivo que 
            // muestra un mensaje de error asociado a un campo específico.
            // 'confirmar_correo': Identificador del campo donde se
            //                     detectó la diferencia.
            // Mensaje: Texto que informa al usuario los correos 
            //          electrónicos no coinciden.
            // La instrucción muestra ek error directamente sobre el 
            // campo de confirmación del correo.
            mostrarError('confirmar_correo', "Los correos electrónicos no coinciden");

            // ok: Variable que contiene el estado general de validación.
            // false: Valor booleano que indica que se detectó un error.
            // La instrucción marca la validación general como incorrecta.
            ok = false;
        }

        // if: Segunda estrctura condicional independiente.
        // p2 !== "": Verifica que el campo de confirmación de contraseña
        //            no esté vacío.
        // p1 !== p2: Compara la contraseña principal con la contraseña de confirmación.
        // La condición verifica que exista una contraseña de confirmación
        // y que ambas contraseñas sean diferentes.
        if (p2 !== "" && p1 !== p2) {

            // mostrarError(): Función que muestra el mensaje visual
            //                 asociado al campo que presenta el error.
            // 'confirmar_contrasena': Identificador del campo
            //                         confirmación de contraseña.
            // Mensaje: Texto mostrado al usuario cuando las contraseñas no coinciden.
            mostrarError('confirmar_contrasena', "Las contraseñas no coinciden");

            // ok = false: Cambia el estado general de la validación
            //             para indicar que eiste un error.
            ok = false;
        }

        // return: Palabra reservada de JavaScript utilizada para
        //         finalizar la función y devolver un valor.
        // ok: Contiene el resultado final de ambas comprobaciones.
        // true: Los valores coinciden correctamente.
        // false: Al menos una de las comparaciones detectó una diferencia.
        // La instrucción devuelve el resultado general de la validación.
        return ok;
    }

        // Proposito: Exigir un minimo de 8 caracteres por seguridad
        // function: Palabra reservada de JS utilizada para declarar una funcion.
        // validarSeguridadClave: Nombre de la función encargada de
        //                        verificar que la contraseña cumpla con
        //                        la longitud minima establecida.
        // (): Indica que la funcion no recibe parametros directamente.
        // La instrucción define la función que valida el requisito
        // minimo de longitud de la contraseña.
        function validarSeguridadClave() {

            // const: Palabra reservada utilizada para declarar una constante
            //        cuto valor no puede ser reasignado.
            // clave: Constante que almacena la referencia al elemento HTML
            //        correspondiente al campo de contraseña.
            // document.getElementById(): Método del objeto document que
            //                            busca en el DOM un elemento cuyo
            //                            atributo "id" coincida con el valor proporcionado.
            // 'contrasena': Identificador HTML del campo de contraseña.
            // La instrucción localiza el campo de contraseña en el DOM y
            // almacena su referencia en la constante "clave".
            const clave = document.getElementById('contrasena');

            // if: Estructura condicional que ejecuta un bloque cuando la
            //     expresión evaluada resulta verdadera.
            // clave.value: Propiedad que contiene el valor introducido
            //              actualmente en el campo de contraseña.
            // trim(): Método de las cadenas de texto que elimina espacios
            //         en blanco al inicio y al final.
            // !== "": Comprueba que el resultado no sea una cadena vacia.
            // &&: Operador logico AND que exige que ambas condiciones sean verdaderas.
            // length: Propiedad de una cadena que devulve la cantidad
            //         de caracteres que contiene.
            // < 8: Operador de comparación que verifica si la longitud
            //      de la contraseña es inferior a 8 caracteres.
            // La condición comprueba que la contraseña no esté vacia y,
            // al mismo tiempo, que tenga menos de 8 carcateres.
            if (clave.value.trim() !== "" && clave.value.length < 8) {

                // mostrarError(): Función definida en el mismo archivo
                //                 que muestra visualmente un mensaje de error
                //                 asociado al campo que presenta la validación incorrecta.
                // 'contrasena': Identificador del campo donde se presenta el error.
                // "La clave debe tener al menos 8 caracteres":  Mensaje que
                //                  informa al usuario del requisito.
                // La instrucción muestra el mensaje de error sobre el campo de contraseña.
                mostrarError('contrasena', "La clave debe tener al menos 8 caracteres");

                // return: Palabra reservada de JS que finaliza
                //         la ejecución de la función y devuelve un valor.
                // false: Valor booleano que indica que la validación falló.
                // la instrucción termina la función e informa que la 
                // contraseña no cumple con la longitud minima.
                return false;
            }

            // return: Finaliza la ejecución de la función y devuelve un valor booleano.
            // true: indica que la contraseña supera esta validación.
            // Esta instrucción se ejecuta cuando la contraseña tiene
            // 8 o mas caracteres o cuando el campo esta vacio, dejando
            // la validación de obligatoriedad a la función correspondiente.
            return true;
        }

        // Proposito: Verificar que se acepten los terminos legales (RF05)
        // function: palabra reservada de JS utilizada para declarar una función.
        // validarTerminos: Nombre de la función encargada de verificar
        //                  que el usuario haya aceptado los terminos y
        //                  condiciones antes de continuar.
        // (): Indica que la función no recibe parametros directamente.
        // La instrucción define la función encargada de validar el
        // estado del checkbox de aceptación de terminos.
        function validarTerminos() {

            // const: Palabra reservada utilizada para declarar una cosntante
            //        cuyo valor no puede ser reasignado.
            // check: Constante qee almacena la referencia al elemento HTML,
            //        correspondiente a la casilla de aceptación.
            // document.getElementById(): Método del objeto document que
            //                            busca en el DOM un elemento cuyo
            //                            atributo "id" coincida con el valor proporcionado.
            // 'aceptación_terminos': Identificador HTML asignado al checkbox,
            // La instrucción localiza la casilla de aceptación en el DOM y
            // almacena su referencia en la constante "check".
            const check = document.getElementById('aceptacion_terminos');

            // if: Estrcutura condicional que ejecuta un bloque cuando la
            //     condición evaluada resulta verdadera.
            // check: Propiedad booleana de los elementos HTML de tipo
            //        checkbox que indica si la casilla esta seleccionada.
            //        - true - casilla marcada.
            //        - false - casilla desmarcada.
            // !: Operador logico NOT que invierte el valor booleano.
            // !check.checked: Será true cuando la casilla no esté marcada.
            // La condición verifica si el usuario no ha seleccionado la 
            // casilla se aceptación de términos
            if (!check.checked) {

                // mostrarError(): función definida en el mismo archivo
                //                 utilizada para mostrar visualmente un
                //                 mensaje de error asociado a un elemento.
                // 'aceptacion_terminos': Identificador del elemento HTML
                //                        donde se detectó el problema.
                // "Debe aceptar los términos para continuar" Mensaje que 
                //                   mostrará al usuario.
                // La instrucción muestra el mensaje de validación asociado
                // al checkbox cuando no está seleccionado.
                mostrarError('aceptacion_terminos', "Debe aceptar los términos para continuar");

                // return: Palabra reservada de JS utilizada para 
                //         finalizar la ejecución de la función y devolver un valor.
                // false: Valor booleano que indica que la validación falló.
                // La instrucción termina la función y comunica al codigo
                // que la aceptación de terminos no fue realizada.
                return false;
            }

            // return: Finaliza la ejecución de la función y devuelve un valor booleano.
            // true: Indica que l condición de aceptación fue cumplida.
            // La instrucción se ejecuta cuando el checkbox esta marcado.
            return true;
        }

        // ---- SECCIÓN 3: AYUDANTES VSUALES (FRONTEND) ----------------

        // Función que "dibuja" el error en la pantalla
        // function: Palabra reservada de JS utilizada para declarar una fucnión.
        // mostrarError: Nombre de la función encargada de motrar
        // visualmente un mensaje de error asociado a un elemento del formulario.
        // id: Parámetro que recibe el identificador HTML del elemento que presenta el error.
        // mensaje: Parámetro que recibe el texto que se mostrará eñ
        //          usuario como mensaje de validación.
        // La instrucción define una función reutilizable que recibe el
        // identificador del campo y el mensaje correspondiente para
        // presentar visualmente el error.
        function mostrarError(id, mensaje) {

            // const: Palabra reservada para declarar una constante.
            // span: constante que almacenará la referencia al elemento HTML
            //       destinado a mostrar el mensaje de error.
            // document.getElementById(id): Método que busca en el DOM un
            //                              elemento cuyo atributo "id" coincida
            //                              con el valor proporcionado.
            // 'error-' + id: Operador  + utilizando para contener del
            //                Genera dinamicamente el identificador del
            //                elemento donde se mostrará el error.
            // Por ejemplo, si id = "corrreo_electronico", el resultado será:
            // mensaje de error y almacena su referencia en "span".
            const span = document.getElementById('error-' + id);

            // const: Declara una constante
            // input: declara que almacena la referencia al elemento HTML
            //        que origino el error.
            // document.getElementById(id): Busca en el DOM el elemento cuyo
            //                              atributo "id" coincide con el parametro.
            // La instrucción obtiene el campo que se esta validando y
            // almacena su referencia en "input".
            const input = document.getElementById(id);

            // if: Estructura condicional.
            // span: Referencia al elemento destinado a mostrar el error.
            // En una condición, un objeto existente se evalua como verdadero.
            // (truthy), mientras que null se evalua como falso.
            // La isntrucción verifica si el elemento de mensaje de error
            // fue encontrado correctamente en el DOM..
            if (span) {

                // textContent: Propiedad que permite establecer o recuperar
                //              el contendio de texto de un elemento HTML.
                // mensaje: Parametro que contiene el texto del error.
                // La instrucción reemplaza el contenido del elemento span
                // pro el mensaje recibido por la función.
                span.textContent = mensaje;

                // style: Propiedad que permite acceder directamente a los
                //        estilos CSS e linea de un elemento HTML,
                // display: Propiedad CSS que controla si el elemento se
                //          muestra u oculta.
                // 'block': Valor CSS que hace que el elemento se comporte
                //          como un bloque y sea visible.
                // La instrucción hace visible el elemento que contiene el mensaje de error.
                span.style.display = 'block';
            }

            // if: Estructura condicional que comprueba si el elemento
            //     asociado al campo fue encontrado correctamente.
            // input: Referencia al elemento HTML presentó el error.
            // Si el elemento existe, la condición se evalua como verdadera
            if (input) {

                // classList: Propiedad que proporciona acceso a la lista
                //            de clases CSS asociadas a un elemento HTML.
                // add():  Método que agrega una clase CSS al elemento.
                // 'input-error': Nombre de la clase CSS que se añade al
                //                campo para aplicar el estilo visual
                //                correspondiente al estadp de error.
                // La instrucción añade la clase "input-error" al elemento
                // para identificarlo visualmente como un campo con error.
                input.classList.add('input-error');  // Pone el borde rojo
            }
        }

        // Función que limpia la pantalla para una nueva validación
        // function: Palabra reservada de JS utilizada para declarar una función.
        // limpiarErrores: Nombre de la función encargada de eliminar
        //                 los mensajes y estilos visuales generados por
        //                 las validaciones anteriores.
        // (): Indica que la función no recibe parametros directamente.
        // La instucción define una función reutilizable que restablece
        // el estado visual del formulario antes de iniciar una nueva validación.
        function limpiarErrores() {

            // Buscamos todos los mensajes de error y los ocultamos
            // document: Objeto global del navegador qe representa el
            //           documento HTML actual
            // querySelectorAll(): Método que permite localizar todos los
            // elementos del DOM que coincidan con un selector CSS determinado.
            // 'error-campo' Selector CSS que identifica todos los elementos
            //               utilizados para mostrar mensajes de error.
            // La instrucción obtiene una colección con todos los elements
            // que poseen la clase "error-campo".

            // forEach(): Método utilizado para recorrer cada elemento
            //            de la colección obtenida por quetySelectorAll().
            // s: Parámetro de la función flecha que representa el 
            //    el elemetno actual durante cada iteración.
            // =>: Sintaxis utilizada para definir una función flecha.
            // La instrucción ejecuta el bloque siguiente una vez por
            // cada mensaje de error encontrado.
            document.querySelectorAll('.error-campo').forEach(s => {

                // textcontent: Propiedad utilizada para consultar o
                //              modificar el contenido de texto de un
                //              elemento HTML
                // "": cadena vacia.
                // La instrucción elimina el texto contenido actualmente
                // en el elemento que mostraba el mensaje de error.
                s.textContent = "";

                // style: Propiedad que permite acceder a los estilos
                //        CSS aplicados directamente al elemento.
                // display: Propiedad CSS que controla la visualización del elemento
                // 'none': Valor CSS que oculta completamente el elemento.
                // La isntrucción oculta el elemento utilizado para mostrar el mensaje de error,
                s.style.display = 'none';
            })

            // Quitamos los bordes rojos de todos los inputs
            // document.querySelectorAll(): Busca utilizado un selector CSS.
            // 'input-campo': Selector que identifica los elementos
            //                input cuyo atributo type es checkbox.
            // ,: Permite combinar ambos selectores en una unica busqueda.
            // La instrucción obtiene todos los campos de entrada normales
            // y todas las casilas de verificación del formulario.

            // forEach(): Recorre cada elemento obtenido por querySelectorAll
            // i: Parámetro que representa el elemento actual de la
            //    colección durante cada iteración.
            // La instrucción ejecuta el bloque para cada campo encontrado.
            document.querySelectorAll('.input-campo, input[type="checkbox"]').forEach (i => {

                // classList: Propiedad que proporciona acceso a la lista
                //            de clases CSS asociadas al elemento.
                // remove(): Método que elimina una clase CSS del elemento.
                // 'input-error': clase utilizada para identificar visualmente un campo que presenta un error.
                // La instrucción elimina la clase "input-error" y devuelve el campo a su estado visual normal.
                i.classList.remove('input-error');
            });
        }
});