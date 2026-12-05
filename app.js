/* ============================================================
   Refugio Huellitas - interactividad (JavaScript nativo)
   - Guarda los casos reportados en localStorage.
   - Añade los casos guardados a la tabla de rescates.
   - Filtra la tabla por texto y nivel de urgencia.
   Sin frameworks ni dependencias externas.
   ============================================================ */

(function () {
  "use strict";

  var CLAVE_CASOS = "huellitas.casos.v1";
  var CODIGO_BASE = 5;

  var CATEGORIAS = {
    perros: "Perros",
    gatos: "Gatos",
    "fauna-silvestre": "Fauna silvestre"
  };

  var URGENCIAS = {
    alta: { texto: "Alta", clase: "badge--alta" },
    media: { texto: "Media", clase: "badge--media" },
    baja: { texto: "Baja", clase: "badge--baja" }
  };

  var ESTADO_NUEVO = { texto: "En evaluación", clase: "badge--neutral" };

  /* --- Utilidades -------------------------------------------------------- */

  function normalizar(texto) {
    return String(texto || "")
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .toLowerCase()
      .trim();
  }

  function leerCasos() {
    try {
      var crudo = window.localStorage.getItem(CLAVE_CASOS);
      if (!crudo) {
        return [];
      }

      var datos = JSON.parse(crudo);
      if (!Array.isArray(datos)) {
        return [];
      }

      return datos.filter(function (caso) {
        return caso && typeof caso === "object" && typeof caso.codigo === "string";
      });
    } catch (error) {
      return [];
    }
  }

  function guardarCasos(casos) {
    try {
      window.localStorage.setItem(CLAVE_CASOS, JSON.stringify(casos));
      return true;
    } catch (error) {
      return false;
    }
  }

  function formatearFecha(fecha) {
    function dosDigitos(numero) {
      return String(numero).padStart(2, "0");
    }

    return (
      dosDigitos(fecha.getDate()) +
      "/" +
      dosDigitos(fecha.getMonth() + 1) +
      "/" +
      fecha.getFullYear()
    );
  }

  function generarCodigo(casos) {
    var maximo = CODIGO_BASE;

    casos.forEach(function (caso) {
      var numero = parseInt(String(caso.codigo || "").replace(/\D/g, ""), 10);
      if (!isNaN(numero) && numero > maximo) {
        maximo = numero;
      }
    });

    return "R-" + String(maximo + 1).padStart(3, "0");
  }

  /* --- Construcción de filas --------------------------------------------- */

  function crearBadge(texto, clase) {
    var badge = document.createElement("span");
    badge.className = "badge " + clase;
    badge.textContent = texto;
    return badge;
  }

  function crearCelda(etiqueta, contenido) {
    var celda = document.createElement("td");
    celda.setAttribute("data-label", etiqueta);

    if (typeof contenido === "string") {
      celda.textContent = contenido;
    } else {
      celda.appendChild(contenido);
    }

    return celda;
  }

  function crearFila(caso) {
    var urgencia = URGENCIAS[caso.urgencia] || {
      texto: caso.urgencia || "Sin definir",
      clase: "badge--neutral"
    };

    var fila = document.createElement("tr");
    fila.setAttribute("data-urgencia", caso.urgencia || "");
    fila.setAttribute("data-codigo", caso.codigo || "");

    var codigo = document.createElement("span");
    codigo.className = "case-code";
    codigo.textContent = caso.codigo || "";

    var titulo = document.createElement("span");
    titulo.className = "case-title";
    titulo.textContent = caso.titulo || "Caso sin título";

    fila.appendChild(crearCelda("Código", codigo));
    fila.appendChild(crearCelda("Fecha", caso.fecha || ""));
    fila.appendChild(crearCelda("Título del caso", titulo));
    fila.appendChild(
      crearCelda("Categoría", CATEGORIAS[caso.categoria] || caso.categoria || "Sin categoría")
    );
    fila.appendChild(crearCelda("Urgencia", crearBadge(urgencia.texto, urgencia.clase)));
    fila.appendChild(
      crearCelda(
        "Estado",
        crearBadge(caso.estado || ESTADO_NUEVO.texto, ESTADO_NUEVO.clase)
      )
    );

    return fila;
  }

  /* --- Tabla de rescates -------------------------------------------------- */

  function actualizarTotal() {
    var total = document.getElementById("total-casos");
    var tabla = document.getElementById("tabla-rescates");

    if (!total || !tabla) {
      return;
    }

    total.textContent = String(tabla.querySelectorAll("tbody tr").length);
  }

  function agregarCasosGuardados() {
    var cuerpo = document.getElementById("cuerpo-tabla");

    if (!cuerpo) {
      return;
    }

    leerCasos().forEach(function (caso) {
      cuerpo.insertBefore(crearFila(caso), cuerpo.firstChild);
    });

    actualizarTotal();
  }

  function mostrarAvisoRegistro() {
    var aviso = document.getElementById("aviso-registro");
    var tabla = document.getElementById("tabla-rescates");

    if (!aviso || !tabla) {
      return;
    }

    var parametros = new URLSearchParams(window.location.search);
    var codigo = parametros.get("nuevo");

    if (!codigo) {
      return;
    }

    var fila = null;

    Array.prototype.forEach.call(tabla.querySelectorAll("tbody tr"), function (tr) {
      var etiqueta = tr.querySelector(".case-code");

      if (etiqueta && normalizar(etiqueta.textContent) === normalizar(codigo)) {
        fila = tr;
      }
    });

    if (!fila) {
      return;
    }

    aviso.textContent =
      "El caso " + codigo + " se registró correctamente y ya aparece en la tabla.";
    aviso.hidden = false;
    fila.classList.add("is-nueva");

    try {
      window.history.replaceState(null, "", window.location.href.split("?")[0]);
    } catch (error) {
      /* En algunos navegadores file:// no permite modificar el historial. */
    }

    window.setTimeout(function () {
      if (typeof fila.scrollIntoView === "function") {
        fila.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    }, 200);
  }

  function iniciarFiltros() {
    var tabla = document.getElementById("tabla-rescates");

    if (!tabla) {
      return;
    }

    var buscador = document.getElementById("buscar");
    var filtroUrgencia = document.getElementById("filtrar-urgencia");
    var contador = document.getElementById("contador-resultados");
    var vacio = document.getElementById("estado-vacio");

    function aplicarFiltros() {
      var texto = normalizar(buscador ? buscador.value : "");
      var urgencia = filtroUrgencia ? filtroUrgencia.value : "";
      var filas = Array.prototype.slice.call(tabla.querySelectorAll("tbody tr"));
      var visibles = 0;

      filas.forEach(function (fila) {
        var coincideTexto =
          !texto || normalizar(fila.textContent).indexOf(texto) !== -1;
        var coincideUrgencia =
          !urgencia || normalizar(fila.getAttribute("data-urgencia")) === urgencia;
        var visible = coincideTexto && coincideUrgencia;

        fila.hidden = !visible;

        if (visible) {
          visibles += 1;
        }
      });

      if (contador) {
        contador.textContent =
          visibles === 1
            ? "Mostrando 1 de " + filas.length + " casos"
            : "Mostrando " + visibles + " de " + filas.length + " casos";
      }

      if (vacio) {
        vacio.hidden = visibles > 0;
      }
    }

    if (buscador) {
      buscador.addEventListener("input", aplicarFiltros);
    }

    if (filtroUrgencia) {
      filtroUrgencia.addEventListener("change", aplicarFiltros);
    }

    aplicarFiltros();
  }

  /* --- Formulario de reporte --------------------------------------------- */

  function iniciarFormulario() {
    var formulario = document.getElementById("formulario-rescate");

    if (!formulario) {
      return;
    }

    var mensaje = document.getElementById("mensaje-error");

    formulario.addEventListener("submit", function (evento) {
      evento.preventDefault();

      if (!formulario.checkValidity()) {
        formulario.reportValidity();
        return;
      }

      var datos = new FormData(formulario);
      var titulo = String(datos.get("titulo") || "").trim();
      var descripcion = String(datos.get("descripcion") || "").trim();
      var categoria = String(datos.get("categoria") || "");
      var urgencia = String(datos.get("urgencia") || "");

      if (!titulo || !descripcion || !CATEGORIAS[categoria] || !URGENCIAS[urgencia]) {
        if (mensaje) {
          mensaje.textContent = "Revisa los campos obligatorios antes de continuar.";
          mensaje.hidden = false;
        }
        return;
      }

      var casos = leerCasos();
      var codigo = generarCodigo(casos);

      casos.push({
        codigo: codigo,
        fecha: formatearFecha(new Date()),
        titulo: titulo,
        categoria: categoria,
        urgencia: urgencia,
        descripcion: descripcion,
        estado: ESTADO_NUEVO.texto
      });

      if (!guardarCasos(casos)) {
        if (mensaje) {
          mensaje.textContent =
            "No se pudo guardar el caso. Verifica que el navegador permita el almacenamiento local para este archivo.";
          mensaje.hidden = false;
        }
        return;
      }

      window.location.href = "rescates.html?nuevo=" + encodeURIComponent(codigo);
    });
  }

  /* --- Arranque ----------------------------------------------------------- */

  iniciarFormulario();
  agregarCasosGuardados();
  mostrarAvisoRegistro();
  iniciarFiltros();
})();
