// =====================================================
// ARCHIVO: menu_usuario.js
// FUCIÓN: Abrir y cerrar el menú desplegable del
//         ícono de usuario autenticado - CU-02
// =====================================================

// document: Objeto golbal del navegador que representa el documento
//           HTML actual y proporcioan acceso a su estructura DOM.
//
// addEventListener(): Método utilizado para registrar un controlador
//                     de eventos que será ejecutado cuando ocurra
//                     un evento determinado.
//
// 'DOMContentLoaded': Evento que se dispara cuando el navegador 
//                     ha terminado de precesar el codigo HTML y el DOM
//                     ya se encuentra completamente cosntruido.
//                     No espera necesariamente la carga de imagenes
//                     u otros recuros externos.
//
// function(): Función anonima que actua como callback del evento.
//             El codigo contenido dentro de esta función se ejecutará
//             cuando ocurra el evento 'DOMContnetLoaded'.
//
// La instrucción registra un controlador para ejecutar el codigo
// del archivo unicamente cuando los ele,e tos HTML necesarios ya
// esten disponibles en el DOM.
document.addEventListener('DOMContentLoaded', function () {

    // const: Palabra reservada de JS utilizada para declarar
    //        una constante cuyo valor no puede ser reasignado.
    //
    // boton: Nombre de la constante que almacenará la referencia la
    //        elemento HTML correspodneinte al botón que controla el
    //        menú desplegable del usuario.
    //
    // document: Objeto global del navegador que representa el docun¿mento
    //              HTML actual y permite acceder a lso elementos del DOM.
    //
    // getElementById(): Método del objeto document que busca y devuelve
    //                   el elemento cuyo atributo "id" coincide
    //                   excactamente con el valor proporcionado.
    //
    // 'boton-menu-usuario': identificador HTML utilizado para localizar
    //                       el boton del menú del usuario.
    //
    // La instrucción busca en en DOM el elemento cuyo id es
    // "boton-menu-usuario" y almacena su referencia en la constante
    // "boton" para poder utilizarla posteriormente en JS.
    const boton = document.getElementById('boton-menu-usuario');

    // const: Palabra reservada de JS utiliazda para declarar
    //        una constante cuyo valor no puede ser reasignado.
    //
    // menu: Nombre de la constante que almacenará la referencia al
    //       elemento HTML que contiene el menú desplegable del usuario.
    //
    // document: Objeto global del navegador que representa el documento
    //           HTML actual y permite accedre a los elementos del DOM.
    //
    // getElementById(): Método del objeto document que busca y devuelve
    //                   el elemento cuyo atributo "id" coincide
    //                   exactamente con el valor porporcionado.
    //
    // 'menu-desplegable-usuario': Identificador HTML utilizado para
    //                             localizar el contenedor que contiene
    //                             las opciones del menú del usuario.
    //
    // La información busca el en DOM el elemento cuyo id es
    // "menu-desplegable.usuario" y almacena su referencia en la
    // constante "menu" para poder manipularlo posteriormente mendiante KS.
    const menu = document.getElementById('menu-desplegable-usuario');
    
    // Si no hay sesion activa, estos elementos no ecisten en el HTML
    // ver el {% lese %} del Momento 4) - sin esta verificación,
    // el script fallaria en cuañquier página sin sesión.
    //
    // if: Estructura condicional de JS utilizada para
    //     ejecutar una instrucción unicamente cuando la condición
    //     evaluada resulta verdadera.
    //
    // !: Operador logico NOT que invierte el valor booleano de una expresión.
    // !boton: Se evalua como true cuando la variable "boton" no
    //         contiene una referencia válida a un elemento del DOM.
    // ||: Operador lógico OR que devuelve true cuando al menos una
    // de las dos condiciones evaluadas es verdadera.
    //
    // !menu: Se evalua como true cuado la variable "menu" no
    //        contiene una referencia valida a un elemento del DOM.
    //
    // return: Palabra reservada de JS utilizada para finalizar
    //         inmediatamente la ejecución de la función actual.
    // En este caso, "return" no devuelve un valor; simplemente
    // interrumpe la ejecución de la función.
    
    // La instrucción comprueba si no existe el botón, no existe el
    // menú, o no existen ambos elementos. Si cualquiera de las dos
    // referencia no está disponible, la función termina inmediatamente
    // sin ejecutar el código posterior.
    if (!boton || !menu) return;

// Al hacer clic en el ícono, alterna la clase 'abierto'
// boton: Referencia al elemento HTML que representa el botón
//       utilizado para abrir o cerrar el menú del usuario.

// addEventListener(): Método de JavaScript utilizado para registrar
//                     una función que será ejecutada cuando ocurra
//                     un evento sobre ele elemento.

// 'click': Nombre del evento que se produce cuando el usuario
//          hace clic sobre el botón.

// function(evento): Función callback que será ejecutada cuando 
//                   ocurra el evento "click".
// evento: Parámetro que recibe el objeto Event generado por el
//         navegador y que contiene la información del evento.

// La instrucción registra un controlador de eventos para ejecutar
// una serie de acciones cada vez que el usuario hace clic sobre
// el botón del menú.
boton.addEventListener('click', function(evento) {

    // evento: Objeto Event correspondiente al clic realizado sobre el botón.

    // stopPropagation(): Método del objeto Event que detiene la
    //                    propagación del evento hacia otros elementos
    //                    que se encuentra en niveles superiores del DOM.

    // La instrucción evita que el evento "click" continúe propagandose
    // al documento y active otros controladores asociados al mismo evento.
    evento.stopPropagation();

    // menu: Referencia al elemento HTML que contiene el menú desplegable.

    // classList: Propiedad que proporciona acceso a la lista de
    //            clases CSS asociadas al elemento.

    // toggle(): Método de classList que agrega la clase indicada si
    //           no existe y la elimina si ya existe.

    // 'abierto': Clase CSS utilizada para representar el estado visible
    //            del menú.

    // La instrucción alterna el estado de la clase "abierto":
    // - Si no existe, la agrega y el menú se muestra.
    // - Si existe, la elimina y el menú se oculta.
    menu.classList.toggle('abierto');
});

// Al hacer clic en cualquier otro lugar de la página, cierra el menú
// document: Objeto global del navegador que representa el
//           documento HTML actual.

// addEventListener(): Método utilizado para registrar un
//                     controlador de eventos sobre el documento.

// 'click': Evento que se dispara cuando el usuario realiza un
//          clic sosbre un elemento de la página.

// function(): Función anónima que será ejecutada cadavez que
//             se produzca un evento "click" en el documento.

// La instrucción registra un controlador global que detecta
// cualquier clic realizado fuera del botón del menú.
document.addEventListener('click', function() {

    // menu: Referencia al elemento HTML que contiene el menú 
    //       desplegable del usuario

    // classList: Propiedad que proporciona acceso a las clases CSS
    //            asociadas al elemento.

    // remove(): Método de classList que elimina una clase específica
    //           del elemento.

    // 'abierto': Clase CSS utilizada para representar el estado.
    //            visible del menú.

    // La instrucción elimina la clase CSS "abierto" del menú.
    // Al eliminarla, el selector CSS:

    // .menu-desplegable.abierto

    // deja de coincidir con el elemento y vuelve a aplicarse:

    //.menu-desplegable {
    //    display: none;
    // }

    // Por tanto, el menú vuelve a ocultarse.
    menu.classList.remove('abierto');
    });
});

// Control del menú hamburguesa en dispositivos móviles
document.addEventListener('DOMContentLoaded', function () {
    const botonHamburguesa = document.getElementById('boton-hamburguesa');
    const menuMovil = document.getElementById('menu-movil');

    if (!botonHamburguesa || !menuMovil) {
        return;
    }

    const cerrarMenuMovil = function () {
        menuMovil.classList.remove('abierto');
        botonHamburguesa.setAttribute('aria-expanded', 'false');
    };

    botonHamburguesa.addEventListener('click', function (evento) {
        evento.stopPropagation();
        const estaAbierto = menuMovil.classList.toggle('abierto');
        botonHamburguesa.setAttribute('aria-expanded', estaAbierto ? 'true' : 'false');
    });

    menuMovil.addEventListener('click', function (evento) {
        evento.stopPropagation();
    });

    document.addEventListener('click', function () {
        if (menuMovil.classList.contains('abierto')) {
            cerrarMenuMovil();
        }
    });

    document.addEventListener('keydown', function (evento) {
        if (evento.key === 'Escape' && menuMovil.classList.contains('abierto')) {
            cerrarMenuMovil();
        }
    });
});
