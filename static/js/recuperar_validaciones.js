// ==============================================================
// ARCHIVO: recuperar_validaciones.js
// FUNCIÓN: Validaciones del lado del cliente y cuenta regresiva
//          para el módulo "Recuperar contraseña"
// ==============================================================

document.addEventListener('DOMContentLoaded', function () {
    const formularioSolicitar = document.getElementById('formulario-solicitar');
    const formularioVerificar = document.getElementById('formulario-verificar');
    const formularioNueva = document.getElementById('formulario-nueva');
    const botonReenviar = document.getElementById('boton-reenviar');

    const patronCorreo = /^[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*@(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$/;
    const patronCodigo = /^\d{6}$/;

    if (formularioSolicitar) {
        formularioSolicitar.addEventListener('submit', function (evento) {
            evento.preventDefault();
            limpiarErrores();

            const correo = document.getElementById('correo_electronico');
            const valor = correo.value.trim();
            let esValido = true;

            if (valor === '') {
                mostrarError('correo_electronico', 'Este campo es obligatorio');
                esValido = false;
            } else if (!patronCorreo.test(valor)) {
                mostrarError(
                    'correo_electronico',
                    'Correo electrónico inválido. Verifique e intente nuevamente'
                );
                esValido = false;
            }

            if (esValido) {
                formularioSolicitar.submit();
            }
        });
    }

    if (formularioVerificar) {
        const campoCodigo = document.getElementById('codigo');
        if (campoCodigo) {
            campoCodigo.addEventListener('input', function () {
                campoCodigo.value = campoCodigo.value.replace(/\D/g, '').slice(0, 6);
            });
        }

        formularioVerificar.addEventListener('submit', function (evento) {
            evento.preventDefault();
            limpiarErrores();

            const valor = campoCodigo.value.trim();
            let esValido = true;

            if (valor === '') {
                mostrarError('codigo', 'Este campo es obligatorio');
                esValido = false;
            } else if (!patronCodigo.test(valor)) {
                mostrarError('codigo', 'El código debe tener 6 dígitos numéricos');
                esValido = false;
            }

            if (esValido) {
                formularioVerificar.submit();
            }
        });
    }

    if (formularioNueva) {
        formularioNueva.addEventListener('submit', function (evento) {
            evento.preventDefault();
            limpiarErrores();

            const campoClave = document.getElementById('contrasena');
            const campoConfirmar = document.getElementById('confirmar_contrasena');
            const clave = campoClave.value;
            const confirmar = campoConfirmar.value;
            let tieneVacios = false;

            if (clave.trim() === '') {
                mostrarError('contrasena', 'Este campo es obligatorio');
                tieneVacios = true;
            }
            if (confirmar.trim() === '') {
                mostrarError('confirmar_contrasena', 'Este campo es obligatorio');
                tieneVacios = true;
            }
            if (tieneVacios) {
                return;
            }

            if (clave !== confirmar) {
                mostrarError(
                    'confirmar_contrasena',
                    'Las contraseñas no coinciden. Verifique e intente nuevamente'
                );
                return;
            }

            if (clave.length < 8) {
                mostrarError('contrasena', 'La contraseña debe tener al menos 8 caracteres');
                return;
            }

            formularioNueva.submit();
        });
    }

    if (botonReenviar) {
        let segundos = parseInt(botonReenviar.getAttribute('data-espera') || '0', 10);

        if (segundos > 0) {
            botonReenviar.disabled = true;
            botonReenviar.textContent = 'Reenviar código (' + segundos + 's)';

            const temporizador = setInterval(function () {
                segundos -= 1;
                if (segundos <= 0) {
                    clearInterval(temporizador);
                    botonReenviar.disabled = false;
                    botonReenviar.textContent = 'Reenviar código';
                } else {
                    botonReenviar.textContent = 'Reenviar código (' + segundos + 's)';
                }
            }, 1000);
        }
    }

    function mostrarError(id, mensaje) {
        const span = document.getElementById('error-' + id);
        const input = document.getElementById(id);

        if (span) {
            span.textContent = mensaje;
            span.style.display = 'block';
        }

        if (input) {
            input.classList.add('input-error');
        }
    }

    function limpiarErrores() {
        document.querySelectorAll('.error-campo').forEach(function (s) {
            s.textContent = '';
            s.style.display = 'none';
            s.classList.remove('rc-error-visible');
        });

        document.querySelectorAll('.input-campo').forEach(function (i) {
            i.classList.remove('input-error');
        });
    }
});
