document.addEventListener("DOMContentLoaded", () => {
    const pista = document.getElementById("pista-carrusel");
    const btnIzquierda = document.getElementById("flecha-izquierda");
    const btnDerecha = document.getElementById("flecha-derecha");

    if (!pista || !btnIzquierda || !btnDerecha) {
        return;
    }

    let indiceObjetivo = 0;
    let temporizadorSnap = null;

    const obtenerTarjetasVisibles = () =>
        Array.from(pista.querySelectorAll(".tarjeta:not([hidden])"));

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
        const tolerancia = 2;
        const maxScroll = pista.scrollWidth - pista.clientWidth;

        if (maxScroll <= tolerancia) {
            btnIzquierda.disabled = true;
            btnDerecha.disabled = true;
            btnIzquierda.classList.add("carrusel__flecha--deshabilitada");
            btnDerecha.classList.add("carrusel__flecha--deshabilitada");
            return;
        }

        const enInicio = pista.scrollLeft <= tolerancia;
        const enFin = pista.scrollLeft >= maxScroll - tolerancia;

        btnIzquierda.disabled = enInicio;
        btnDerecha.disabled = enFin;
        btnIzquierda.classList.toggle("carrusel__flecha--deshabilitada", enInicio);
        btnDerecha.classList.toggle("carrusel__flecha--deshabilitada", enFin);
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

    btnIzquierda.addEventListener("click", () => {
        if (btnIzquierda.disabled) return;
        const { paso } = obtenerMetricas();
        const actual = Math.round(pista.scrollLeft / paso);
        const base = Math.abs(indiceObjetivo - actual) <= 1 ? indiceObjetivo : actual;
        desplazarAIndice(base - 1);
    });

    btnDerecha.addEventListener("click", () => {
        if (btnDerecha.disabled) return;
        const { paso } = obtenerMetricas();
        const actual = Math.round(pista.scrollLeft / paso);
        const base = Math.abs(indiceObjetivo - actual) <= 1 ? indiceObjetivo : actual;
        desplazarAIndice(base + 1);
    });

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
