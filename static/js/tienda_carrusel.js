document.addEventListener("DOMContentLoaded", () => {
    const carrusel = document.getElementById("carrusel-plantillas");
    const pista = document.getElementById("pista-carrusel");
    const btnIzquierda = document.getElementById("flecha-izquierda");
    const btnDerecha = document.getElementById("flecha-derecha");
    const inputBusqueda = document.getElementById("busqueda-plantillas");
    const selectCategoria = document.getElementById("filtro-categoria");
    const selectOrden = document.getElementById("orden-precio");
    const mensajeSinResultados = document.getElementById("mensaje-sin-resultados");

    if (!pista) {
        return;
    }

    const todasLasTarjetas = Array.from(pista.querySelectorAll(".tienda-tarjeta"));
    let indiceObjetivo = 0;
    let temporizadorSnap = null;

    const normalizar = (texto) =>
        (texto || "")
            .toString()
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .toLowerCase()
            .trim();

    const obtenerTarjetasVisibles = () =>
        Array.from(pista.querySelectorAll(".tienda-tarjeta:not([hidden])"));

    const obtenerMetricas = () => {
        const tarjetas = obtenerTarjetasVisibles();
        if (tarjetas.length === 0) {
            return { tarjetas, paso: 300, maxIndice: 0 };
        }
        const anchoTarjeta = tarjetas[0].getBoundingClientRect().width;
        const estilosPista = window.getComputedStyle(pista);
        const gap = parseFloat(estilosPista.columnGap || estilosPista.gap || "20") || 20;
        const paso = tarjetas.length > 1
            ? tarjetas[1].offsetLeft - tarjetas[0].offsetLeft
            : anchoTarjeta + gap;
        const visibles = Math.max(1, Math.round((pista.clientWidth + gap) / paso));
        const maxIndice = Math.max(0, tarjetas.length - visibles);
        return { tarjetas, paso, maxIndice };
    };

    const actualizarFlechas = () => {
        if (!btnIzquierda || !btnDerecha) return;

        const tolerancia = 2;
        const maxScroll = pista.scrollWidth - pista.clientWidth;

        if (maxScroll <= tolerancia) {
            btnIzquierda.disabled = true;
            btnDerecha.disabled = true;
            btnIzquierda.classList.add("tienda-carrusel__flecha--deshabilitada");
            btnDerecha.classList.add("tienda-carrusel__flecha--deshabilitada");
            return;
        }

        const enInicio = pista.scrollLeft <= tolerancia;
        const enFin = pista.scrollLeft >= maxScroll - tolerancia;

        btnIzquierda.disabled = enInicio;
        btnDerecha.disabled = enFin;
        btnIzquierda.classList.toggle("tienda-carrusel__flecha--deshabilitada", enInicio);
        btnDerecha.classList.toggle("tienda-carrusel__flecha--deshabilitada", enFin);
    };

    const desplazarAIndice = (nuevoIndice) => {
        const { tarjetas, maxIndice } = obtenerMetricas();
        if (tarjetas.length === 0) return;

        indiceObjetivo = Math.max(0, Math.min(maxIndice, nuevoIndice));
        const maxScroll = Math.max(0, pista.scrollWidth - pista.clientWidth);
        const baseOffset = tarjetas[0].offsetLeft;
        const destino = Math.min(maxScroll, tarjetas[indiceObjetivo].offsetLeft - baseOffset);

        pista.scrollTo({ left: destino, behavior: "smooth" });
    };

    const aplicarFiltrosYOrden = () => {
        const termino = normalizar(inputBusqueda ? inputBusqueda.value : "");
        const categoriaSeleccionada = selectCategoria ? selectCategoria.value : "todas";
        const ordenSeleccionado = selectOrden ? selectOrden.value : "sin-orden";

        const ordenadas = [...todasLasTarjetas].sort((a, b) => {
            if (ordenSeleccionado === "asc") {
                return Number(a.dataset.precio) - Number(b.dataset.precio);
            }
            if (ordenSeleccionado === "desc") {
                return Number(b.dataset.precio) - Number(a.dataset.precio);
            }
            return Number(a.dataset.indiceOriginal) - Number(b.dataset.indiceOriginal);
        });

        let visiblesCount = 0;
        ordenadas.forEach((tarjeta) => {
            const nombre = normalizar(tarjeta.dataset.nombre);
            const descripcion = normalizar(tarjeta.dataset.descripcion);
            const categoria = tarjeta.dataset.categoria || "";
            const categoriaNorm = normalizar(categoria);

            const coincideTexto =
                !termino ||
                nombre.includes(termino) ||
                descripcion.includes(termino) ||
                categoriaNorm.includes(termino);

            const coincideCategoria =
                categoriaSeleccionada === "todas" || categoria === categoriaSeleccionada;

            const visible = coincideTexto && coincideCategoria;
            tarjeta.hidden = !visible;
            if (visible) {
                visiblesCount += 1;
            }
            pista.appendChild(tarjeta);
        });

        if (carrusel && mensajeSinResultados) {
            const sinCoincidencias = visiblesCount === 0;
            carrusel.hidden = sinCoincidencias;
            mensajeSinResultados.hidden = !sinCoincidencias;
        }

        indiceObjetivo = 0;
        pista.scrollTo({ left: 0, behavior: "auto" });
        actualizarFlechas();
    };

    if (btnIzquierda) {
        btnIzquierda.addEventListener("click", () => {
            if (btnIzquierda.disabled) return;
            const { paso } = obtenerMetricas();
            const actual = Math.round(pista.scrollLeft / paso);
            const base = Math.abs(indiceObjetivo - actual) <= 1 ? indiceObjetivo : actual;
            desplazarAIndice(base - 1);
        });
    }

    if (btnDerecha) {
        btnDerecha.addEventListener("click", () => {
            if (btnDerecha.disabled) return;
            const { paso } = obtenerMetricas();
            const actual = Math.round(pista.scrollLeft / paso);
            const base = Math.abs(indiceObjetivo - actual) <= 1 ? indiceObjetivo : actual;
            desplazarAIndice(base + 1);
        });
    }

    if (inputBusqueda) {
        inputBusqueda.addEventListener("input", aplicarFiltrosYOrden);
    }
    if (selectCategoria) {
        selectCategoria.addEventListener("change", aplicarFiltrosYOrden);
    }
    if (selectOrden) {
        selectOrden.addEventListener("change", aplicarFiltrosYOrden);
    }

    let rafId = null;
    pista.addEventListener("scroll", () => {
        if (rafId) {
            cancelAnimationFrame(rafId);
        }
        rafId = requestAnimationFrame(actualizarFlechas);

        clearTimeout(temporizadorSnap);
        temporizadorSnap = setTimeout(() => {
            const { paso, maxIndice } = obtenerMetricas();
            indiceObjetivo = Math.max(0, Math.min(maxIndice, Math.round(pista.scrollLeft / paso)));
            actualizarFlechas();
        }, 120);
    });

    window.addEventListener("resize", () => {
        const { tarjetas, maxIndice } = obtenerMetricas();
        indiceObjetivo = Math.max(0, Math.min(maxIndice, indiceObjetivo));
        if (tarjetas[indiceObjetivo]) {
            const baseOffset = tarjetas[0].offsetLeft;
            pista.scrollTo({ left: tarjetas[indiceObjetivo].offsetLeft - baseOffset, behavior: "auto" });
        }
        actualizarFlechas();
    });

    pista.scrollLeft = 0;
    actualizarFlechas();
});
