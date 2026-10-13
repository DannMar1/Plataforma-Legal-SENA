// ====================================================
// ARCHIVO: ingreso_validaciones.js
// FUNCIÓN: Validaciones del lado del cliente para el
//          formulario de inicio de sesión - CU-02
// ====================================================

// document: Objeto global del navegador que representa el
//           documento HTML actual y proporciona métodos para 
//           acceder y manipular sus elementos.

// addEventListener(): Método utilizado para registrar un 
//                      controlador de eventos sobre el objeto
//                      document.
//                      Recibe:
//                      1. El nombre del evento que se desea escuchar.
//                      2. La función que se ejecutará cuando ocurra.

// 'DOMContentLoaded': Evento del navegador qu se dispara cuando
//                     el navegador termina de interpretar el HTML
//                     y construye el DOM (Document Object Model).
//                     Permite ejecutar código JavaScript cuando los
//                     elementos HTML ya están disponibles.

// function(): Función anónima utilizada como callback del evento.
//             Se ejecutará automáticamente cuando ocurra
//             'DOMContentLoaded'.

// La instrucción resgistra un controlador de eventos que espera a
// que el DOM del documento esté completamente construido antes
// de ejecutar las instrucciones contenidas dentro de la función.
document.addEventListener('DOMContentLoaded', function() {

    // const: Palabra reservada de JavaScript utilizada para declarar
    //        una constante cuyo valor no puede ser reasignado.

    // formulario: Nombre de la constante que almacenará la referencia
    //             al elemento HTML correspondiente al formulario
    //             de inicio de sesión.
    
    // document.getElementById(): Método que busca dentro del DOM
    //                            un elemento cuyo atributo "id"
    //                            coincida con el valor proporcionado.

    // 'formulario-ingreso': Idedntificador HTML del formulario definido
    //                       en "ingreso.html"

    //  La instrucción localiza el formulario mediante su atributo
    // "id" y almacena la referencia al elemento en la constante
    // "formulario" para utilizarlo posteriormente en JavaScript.
    const formulario = document.getElementById('formulario-ingreso');
    
    // formulario: Referencia al elemento HTML del formulario obtenida
    //             previamente mediante documet.getElementByIdd().

    // addEventListener(): Método de JavaScript utilizado para registrar
    //                     una función que será ejecutada cuando ocurra
    //                     un evento específico sobre el formulario.

    // 'submit': Evento que se produce cuando el formulario intenta
    //           enviarse, por ejemplo, al pulsar el botón "Ingresar".

    // function(evento): Función callback que será ejecutada cuando se
    //                   produzca el evento "submit".
    // evento: Parámetro que recibe el objeto Event generado por el
    //         navegador para representar el evento ocurrido.

    // La instrucción interpreta el evento de envío del formulario para
    // ejecutar previamente las validaciones definidas en JavaScript.
    formulario.addEventListener('submit', function(evento) {

        // Bloqueamos el envío automático para validar primero
        // evento: Objeto Event recibido por la función callback.

        // preventDefault(): Método del objeto Event que cancela el
        //                   comportamiento predeterminado del evento.

        // En un formulario, el comportamiento predeterminado del evento
        // "submit" es enviar los datos al servidor.

        // La instrucción evita temporalmente ese envío para permitir
        // ejecutar primero las validaciones del formulario.
        evento.preventDefault();

        // Borramos rastro de errores anteriores
        // limpiarErrores(): Función definida dentro del mismo archivo JavaScript.

        // Su función es eliminar los mensajes de error anteriores y
        // retirar las clases CSS asociadas a campos inválidos.

        // La instrucción restablece el estado visual del formulario
        // antes de iniciar una nueva validación.
        LimpiarErrores();

        // Semáforo de validación
        // let: Palabra reservada de JavaScript utilizada para declarar
        //      una variable cuyo valor puede modificarse posteriormente.

        // esValido: Variable utilizada como indicador general del estado
        //           de validación del formulario.

        // true: Valor booleano que representa inicialmente un estado válido

        // La instrucción inicia el proceso suponiendo que el formulario
        // es válido. Si alguna validación falla, el valor cambiará a false.
        let esValido = true;

        // Este incremento solo tiene 2 validaciones en JavaScript
        // (las demás son exclusivamente Python - ver Guía de Desarrollo de la Capa Modelo)
        // validarObligatoriedad(): Función que verifica que los campos
        //                          correo_electornico y contrasena no estén vacíos.

        // !: Operador lógico NOT que invierte el valor booleano retornado.
        
        // Si validarObligatorios() retorna false, entonces:
        // !false -> true

        // esValido = false:
        // Modifica el indicador genral para señalar que el formulario contiene un error.

        // La instrucción ejecuta la primera validación del formulario.
        if (!validarObligatorios()) esValido = false;

        // validarFormatoCorreo(): Función que verifica que el contenido
        // del campo correo_electronico cumpla con el patrón básico definido mediante
        // una expresión regular.

        // Si la función retorna false, esValido también se establece en false.

        // La instrucción ejecuta la segunda validación del formulario.
        if (!validarFormatoCorreo()) esValido = false;

        // Si todo está en verde, se envía al servidor
        // esValido: Variable que contiene el resultado acumulado de las
        // validaciones anteriores.

        // if: Estructura condional que ejecuta el bloque únicamente
        //     cuando la condición evaluada es verdadera.

        // Si esValido es true, significa que las dos validaciones
        // anteriores fueron superadas correctamente.
        if(esValido) {
            
            // formulario.submit(): Método del elemento HTMLFormElement
            //           utilizado para enviar manualmente el formulario.

            // A diferencia del envío automático interceptado mediante 
            // el evento "submit", esta llamada realiza el envío después
            // de que las validaciones JavaScript hayan sido superadas.

            // La insturcción envía los datos del formulario hacia la
            // URL definida en su atributo "action".
            formulario.submit();
        }

        // Cierre e la función callback asociada al evento "submit".
    });

    // Verifica que Correo electrónico y Contraseña no estén vacíos
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarObligatorios: Nombre de la función encargada de verificar
    // que los campos obligatorios dedl formulario contengan información.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función encargada de validar que los
    // campos de correo electrónico y contraseña no estén vacíos.
    function validarObligatorios() {

        // let: Palabra reservada de JavaScript utilizada para declarar}
        //      una variable cuyo valor puede modificarse posteriormente.
        // ok: Variable booleana utilizada para almacenar el resultado
        //     general de la validación.
        // true: Valor inicial que indica que, hasta ese momento, no se
        //       ha detectado ningún error.
        // La variable se inicializa en true y cambiará a false si alguno
        // de los campos obligatorios se encuentra vacío.
        let ok = true;

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado.
        // campos: Constante que almacena un arreglo (Array) con los
        //         identificadores HTML de los campos que serán calidados.
        // []: Sintaxis utilizada para crear un arreglo en JavaScript.
        // 'correo_electronico': Identificador del campo de contraseña.
        // 'contrasena': identificador del campo de contraseña.
        // La instrucción define la colección de campos que la función debe comprobar.
        const campos = ['correo_electronico', 'contrasena'];


        // forEach(): Método de los arreglos utilizado para recorrer
        //            cada elemento de la colección.
        // id: Parámetro de la función flecha que recibe el identificador
        //     del elemento actual del arreglo.
        // =>: Operador utilizado para definir una función flecha (Arrow function).
        // La instrucción recorre cada identificador almacenado en
        // "campos" y ejecuta el bloque para cada uno.
        campos.forEach(id => {

            // const: Declara una constante cuyo valor no puede reasignarse.
            // input: Variable que almacena la referencia al elemento HTML
            //        correspondiente al identificador actual.
            // document.getElementById(): Método que busca en el DOM el
            // elemento cuyo atributo "id" coincide con el valor recibido.
            // id: Identificador actual tomado del arreglo "campos".
            // La instrucción localiza el campo correspondiente y almacena
            // su referencia a la constante "input".
            const input = document.getElementById(id);

            // if: Estructura condicional que ejecuta un bloque cuando
            //     la condición evaluada es verdadera.
            // input.value: Propiedad que contiene el contenido actual
            //              introducido en el campo.
            // trim(): Método de las cadednas que elimina espacios en
            //         blanco al inicio y al final del texto.
            // ===: Operador de comparación estricta que compara valor
            //      y tipo de dato.
            // "": Cadena vacía utilizada para representar ausencia de contenido.
            // La condición comprueba si el campo está vacío después
            // de eliminar los espacios en blanco extremos.
            if (input.value.trim() === "") {

                // mostrarError(): Función definida en el mismo archivo
                // que muestra un mensaje de error asociado al campo indicado.
                // id: Identificador del campo que presenta el error.
                // "Este campo es obligatorio": Mensaje que será mostrado al usuario.
                // La instrucción genera el mensaje de error correspondiente
                // al campo que se encuentra vacío.
                mostrarError(id, "Este campo es obligatorio");

                // ok: Variable que almacena el estado general de la validación.
                // false: Valor booleano que indica que la validación no fue superada.
                // La instrucción genera el mensaje de error correspondiente
                // al campo que se encuentra vacío.
                ok = false;
            }
        });

        // return: Palabra reservada de JavaScript utilizada para
        //         finalizar la ejecución de la función y devolver
        //         un valor al código que realizó la llamada.
        // ok: Contiene el resultado final de la validación.
        //     true -> todos los campos tienen contenido.
        //     false -> al menos uno ded los campos está vacío.
        // La instrucción devuelve el resultado de la validación.
        return ok;
    }

    // Valida que el correo tenga formato usuario@dominio.com
    // function: Palabra reservada de JavaScript utilizada para declarar una función.
    // validarFormatoCorreo: Nombre de la función encargada de
    //                       comprobar que el contenido del campo
    //                       de correo tenga una estructura válida.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función encargada de validar el
    // formato del correo electrónico.
    function validarFormatoCorreo() {

        // const: Palabra reservada utilizada para declarar una
        //        constante cuto valor no puede ser reasignado
        // correo: Cosntante que almacena la referencia al elemento
        //         HTML correspodneinte al campo de correo.
        // document.getElementById(): Método que busca en el DOM un
        //                            elemento cuyo atributo "id"
        //                            coincidA con el valor inidcado.
        // 'correo_electronico': Identificador del campo de correo
        //                       definido en el formulario HTML.
        // La instrucción localiza el campo de correo en el DOM
        // almacena su referenia en la constante "correo".
        const correo = document.getElementById('correo_electronico');

        // const: DEclara una constante.
        // patron: Variable que almacna una expresión regular
        //         utilizada como patron de validación.
        // ^; Indica el inicio de la cadena.
        // [^\s@]+: Exige uno o mas caracteres que no sean espacios
        //          en blanco ni el caracte '@'.
        // @: Exige la presencia del caracter '@'.
        // [^\s@]+: Exige uno o mas caracteres despues del '@' que
        //          tampoco sean espacios ni otro '@'.
        // \: REpresenta un punto literal '.' dentro de la expresión regular.
        // [^\s@]+: Exige uno o mas caracteres despues del punto.
        // $: Indica el final de la cadena.
        // La expresión regular establece la estructura básica que
        // debe cumplir el correo electronico.
        const patron = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        // if: Estructura condicional que ejecuta el bloque cuando
        //     la expresión evaluada resulta verdadera.
        // correo.value: Propiedad que contiene el valor ingresado
        //               actualmente en el campo.
        // trim(): Método de las cadenas de texto que elimina espacios
        //         en blanco al inicio y al final.
        // !== "": Comprueba que el campo no esté vacio.
        // &&: Operador logico AND. Ambas condicones deben ser
        // verdaderas para que el resultado sea true.
        // !: Operador logico NOT que invierte el resultado booleano.
        // patron.test(correo.value): Método test() de una expresión
        //                            regular que cmprueba si el valor
        //                            del campo coincide con el patron.
        // La condición verifica dos situaciones:
        // 1. Que el correo no esté vacío.
        // 2. Que el correo no cumpla con el patron definido.
        // Si ambas condiociones se cumplen, el correo se considera
        // invalido y se ejecuta el bloque condicional.
        if (correo.value.trim() !== "" && !patron.test(correo.value)) {

            // mostrarError(): Función definida en el mismo archivo
            //                 utilizada para mostrar visualmente un
            //                 mensaje de error asoosiado al campo.
            // 'correo_electronico': Identificador del campo que presenta
            //                       el error.
            // Mensaje: Texto que se mostrará al usuario cuando el
            //          correo no cumpla el patrón definido.
            // La instrucción genera el mensaje de error asociado al
            // campo de correo electronico.
            mostrarError('correo_electronico',
                "Correo electrónico invalido. Verifique e intente nuevamemte");

            // return: Palabra reservda de JS que finaliza
            //         la ejecución de la función y devuelve un valor.
            // false: Valor booleano que indica que la validación
            //        no fue superada.
            // La instrucción finaliza la función e infroma al código
            // que realizó la llamda que el correo no cumple con
            // el formato esperado.
            return false;
        }

        // return: Finaliza la ejecución de la función y devuelve
        //         un valor booleano.
        // true: Indica que esta validación fue superada.
        //La instrucción se ejecuta cuando:
        // - El campo está vacío, dejando esa comprobación a
        //   validarObligatorios()..
        // - El correo cim´le con el patrón definido.
        return true;
    }

    // Di buja el mensaje de error junto al campo correspondiente
    // function: Palabra reservada de JS utilizada para
    //           declarar una función.
    // mostrarError: Nombre de la función encargada de mostrar
    //               visualmente un mesaje de error asociado a un
    //               elemento del formulario.
    // id: Patámetro que recibe el identificador HTML del elemento
    //     que presenta el error.
    // mensaje: Parametro que recibe el texto que se mostrará al usuario.
    // La instrucción define una función reutilizable que recibe el
    // identificador del campo y el mensaje correspondiente para
    // mostrar el error en la interfaz.
    function mostrarError(id, mensaje) {

        // const: Palabra reservada utilizada para declarar una constante.
        // span: constante que almacenará la referencia al elemento HTML
        //       destinado a mostrar el mensaje de error.
        // document.getElementById(): Método del objeto document que
        //                            busca un elemento del DOM cuyo
        //                            atributo "id" coincida con el valor indicado.
        // 'error-' + id: Operador utilizado para concatenar cadenas.
        //                Construye dinamicamente el identificador del
        //                elemento donde se mostrará el mensaje.
        // Por ejemplo:
        // id = "corrro_electronico"
        // resultado = "error-correo_electronico"
        // La instrucción localiza el elemento destinado a mostrar
        // el mensaje de error y guarda su referencia en "span".
        const span = document.getElementById('error-' + id);

        // const: Declara una constante.
        // input: Constante que almacenará la referencia al elemento
        //        HTML que originó el error.
        // document.getElementById(id): Busca directamente en el DOM
        //                              el elemento cuyo atributo "id"
        //                              coincide con el parámetro recibido.
        // La instrucción obtiene el campo que presento el error y
        // al macena su referencia en "input".
        const input = document.getElementById(id);

        // if: Estructura condicional utlizada para comprobar si
        //     el elemento encontrado existe.
        // span: Referencia al elemento distinado a mostrar el error.
        // Si span contiene una referencia valida, la condición se evalua como verdadera.
        // La instrucción evita intentar modificar un elemento que
        // no haya sido encontrado en el DOM.
        if (span) {

            // textContent: Propiedad que permite obtener o modificar
            //              el contenido de texto de un elemento HTML.
            // mensaje: Parámetro que coniiene el texto del error.
            // La instrucción reemplaza el contenido textual del
            // elemento por el menaje recibido.
            span.textContent = mensaje;

            // style: Propiedad que permite acceder a os estilos 
            //        CSS aplicados directamente al elemento.
            // display: Propiedad CSS que controla como se muestra el elemento.
            // 'blcck': Valor CSS que hace visible el elemento como
            //          un elemento de bloque.
            // La instrucción hace visuble el contenedor del mensaje.
            span.style.display = 'block';
        }

        // if: Estructura condicional que verifica si el elemento
        //     que origino el error fue encontrado correctmente.
        // input: Referencia al elemento HTML validado.
        // La instrucción evita intentar modificar un elemento que no exista en el DOM.
        if (input) {

            // classList: Propiedad del elemento HTML que proporciona
            //            acceso a la lista de clases CSS asociadas.
            // add(): Método que agrega una clase CSS al elemento.
            // 'input-error': Clase CSS utilizada para identificar
            //                visualmente un campo que presenta un error.
            // La instrucción agregar la clase "inport-error" al campo
            // apara aplicar el estilo visual correspondiente.
            input.classList.add('input-error');
        }
    }

    // Limpia todos los mensajes de error antes de una nueva validación
    // function: Palabra revelada de JS utilizada para
    //           declarar una función.
    // LimpiarErrores: Nombres de la función encargada de eliminar
    //                 los mensajes y estilos visuales generados
    //                 durante una validacióna nterior.
    // (): Indica que la función no recibe parámetros directamente.
    // La instrucción define la función que restablece el estado visual del formulario antes de realizar una nueva validación.
    function LimpiarErrores() {

        // document: Objeto global del navegador que representa el
        //           documento HTML actual
        // querySelectorAll(): Método que permite localizar todos los
        //                     elementos del DOM que coinciden con un
        //                     selector CSS determinado
        // '.error-campo': Selector CSS que identifica los elementos
        //                 utilizados para mostrar mensajes de error.
        // La instrucción obtiene una colección con todos los elementos
        // que pertenecen a la clase "error-campo".
        // forEach: Método utilizado para recorrer cada elemento
        //          de la colección obtenida mediante querySelectorALL().
        // S: Parámetro de la función flecha que representa el elemento
        // actual durante cada iteración.
        // => Sintaxis utilizada para declarar una función flecha.
        // La instrucción ejecuta el bloque para cada mensaje de error
        // encontrado en el documento.
        document.querySelectorAll('.error-campo').forEach(s => {

            // textContent: Propiedad que permite obtener o modificar
            //              el contenido de texto de un elemento HTML.
            // "": Cadena vacia que representa ausencia de contenido.
            // La instrucción elimina el mensaje de error almacenado
            // actualmente en el elemento.
            s.textContent = "";

            // style: Propiedad que permite acceder a los estilos
            //        aplicados directamente al elemento.
            // display: Propiedad CSS que controla la forma en que
            //          el elemento se muestra.
            // 'none': Valor CSS que oculta completamente el elemento.
            // La instrucción oculta el elemento que contiene el
            // mensaje de error.
            s.style.display = 'none';
        });

        // document.querySelectorAll(): Busca todos los elementos del DOM
        //                              que coinciden con el selector CSS
        // '.input-campo': Selector que identifica los campos de entrada
        //                 del formulario.
        // La instrucción obtiene todos los elementos que tienen la clase
        // "input-campo" para retirarles posteriormente el estado visual
        // de error.
        // forEach(): Recorreo cada uno de los elemenbtos encontrasdos.
        // i: Parámetro que representa el elemento actual de la
        //    coección durante iteración.
        // La instrucción ejecuta el bloque para cada campo del formulario.
        document.querySelectorAll('.input-campo').forEach(i => {

            // classlist: Propiedad que proporcina acceso a la lista
            //            de clases CSS asociadas al elemento.
            // remove(): Método utilizado para eliminar una clase CSS.
            // 'input-error': Clase agregada ´reviamente por mostrarError()
            //                para identificar visualmente un campo
            //                que presenta un error.
            // La instrucción elimina la clase "input-error" y devuelve
            // el campo a su estado visual normal.
            i.classList.remove('input-error');
        });

    // }: Llave de cierre correspondiente a la función limpiarErrores().
    //    indica el final del bloque de instrucciones de la función.
    }

// }: Llave de cierre correspondiente a la función anonima utilizada
//    como callback del evento DOMContentLoaded.
//    Indica el final del bloque de código que se ejecuta cuando el
//    DOM ha sido completamente cargado
});