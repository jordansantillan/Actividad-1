# Sistema de Control de Rescate y Adopción — UI Kit

Prototipo funcional del sistema de gestión de un refugio de animales,
desarrollado con HTML5 semántico y un **design system en CSS3 puro** para la
asignatura de Desarrollo de Sistemas Informáticos.

La **Actividad 5** incorpora un UI Kit reutilizable (variables, tipografía,
botones, formularios, cards y badges) sin frameworks ni dependencias externas.
Las páginas del sistema consumen ese UI Kit y añaden interactividad con
JavaScript nativo.

## Páginas

| Archivo | Descripción |
|---|---|
| `index.html` | Showcase del UI Kit: paleta, tipografía y todos los componentes |
| `dashboard.html` | Dashboard del refugio: cifras, proceso y casos recientes |
| `reportar.html` | Formulario para registrar un animal rescatado |
| `rescates.html` | Tabla con el listado de casos registrados y filtros |

## Estructura

    ├── index.html
    ├── dashboard.html
    ├── reportar.html
    ├── rescates.html
    ├── app.js
    ├── style.css
    └── README.md

---

## Páginas del sistema

Las tres páginas del refugio consumen el mismo `style.css`:

| Página | Componentes aplicados |
|---|---|
| `dashboard.html` | Hero, badges, panels de estadísticas, pasos del proceso y cards de casos |
| `reportar.html` | Formularios, selector de urgencia, panels laterales y botones |
| `rescates.html` | Tabla responsive, badges, barra de búsqueda y filtro por urgencia |

### Funcionalidad

`app.js` aporta la interacción sin frameworks ni dependencias externas:

- Al enviar el formulario de `reportar.html`, el caso se guarda en
  `localStorage` con un código correlativo (`R-006`, `R-007`, …) y el navegador
  redirige a `rescates.html`.
- La tabla recupera los casos guardados y los muestra junto a los casos de
  ejemplo, con el total actualizado y un aviso de registro.
- El buscador filtra por código, título o categoría; el selector filtra por
  urgencia. Si no hay coincidencias se muestra un estado vacío.
- Toda la información se escribe con `textContent`, evitando inyecciones de
  HTML. Los datos permanecen en el navegador y no se envían a un servidor.

---

## UI Kit / Componentes

### Cómo enlazar la hoja de estilos

Incluye `style.css` en el `<head>` de cualquier página del proyecto:

```html
<link rel="stylesheet" href="style.css">
```

Todos los componentes consumen las variables declaradas en `:root`; no es
necesario repetir colores, espaciados ni sombras.

### 1. Variables de diseño

Definidas en `style.css` dentro de `:root`:

| Variable | Valor | Uso |
|---|---|---|
| `--color-primary` | `#1f6f4a` | Marca, botón primario, enlaces |
| `--color-secondary` | `#475569` | Botón secundario, texto de apoyo |
| `--color-success` | `#15803d` | Estados exitosos |
| `--color-error` | `#b91c1c` | Errores y acciones destructivas |
| `--color-warning` | `#b45309` | Advertencias |
| `--color-info` | `#1d4ed8` | Información |
| `--space-1` … `--space-9` | `0.25rem` … `6rem` | Escala de espaciado |
| `--radius-sm` … `--radius-full` | `0.375rem` … `999px` | Bordes redondeados |
| `--shadow-sm` … `--shadow-lg` | — | Sombras de cards y paneles |
| `--text-xs` … `--text-3xl` | `0.75rem` … `clamp(2rem, …)` | Escala tipográfica |

### 2. Tipografía y reset

- `*, *::before, *::after { box-sizing: border-box; }`
- Fuente base del sistema (sin Google Fonts ni CDN):
  `system-ui, -apple-system, "Segoe UI", Roboto, ...`
- Escala de títulos `h1`–`h4`, párrafos, texto pequeño y `code`.
- `:focus-visible` global con contorno visible.

### 3. Layout y utilidades

```html
<div class="container">
  <section class="section">
    <header class="section__header">
      <p class="section__eyebrow">Sección</p>
      <h2 class="section__title">Título</h2>
      <p class="section__description">Texto de apoyo.</p>
    </header>

    <div class="grid">
      <div class="panel">Contenido</div>
    </div>
  </section>
</div>
```

| Clase | Función |
|---|---|
| `.container` | Ancho máximo de 1120 px y padding lateral fluido |
| `.section` / `.section--alt` | Espaciado vertical y fondo alterno |
| `.stack` / `.stack--sm` / `.stack--lg` | Columna flex con separación |
| `.grid` / `.grid--wide` | Rejilla responsive con `auto-fit` + `minmax` |
| `.cluster` | Fila flex con salto de línea |
| `.panel` | Superficie con borde, radio y sombra |
| `.text-muted`, `.text-small`, `.text-center` | Utilidades de texto |
| `.visually-hidden` | Contenido solo para lectores de pantalla |

### 4. Botones

```html
<button class="btn btn--primary" type="button">Guardar</button>
<button class="btn btn--secondary" type="button">Cancelar</button>
<button class="btn btn--danger" type="button">Eliminar</button>
```

| Clase | Resultado |
|---|---|
| `.btn` | Base: padding, radio, tipografía y transición |
| `.btn--primary` | Fondo verde de marca |
| `.btn--secondary` | Fondo gris azulado |
| `.btn--danger` | Fondo rojo para acciones destructivas |
| `.btn--outline` / `.btn--ghost` | Variantes ligeras |
| `.btn--sm` / `.btn--lg` | Tamaños reducido y grande |
| `.btn--block` | Ancho completo |

Estados incluidos: `:hover`, `:focus-visible`, `:active` y `:disabled`
(también `[aria-disabled="true"]`).

### 5. Formularios

```html
<div class="form-group">
  <label class="form-label" for="nombre">Nombre</label>
  <input class="form-control" type="text" id="nombre" name="nombre" required>
  <p class="form-hint">Texto de ayuda para el usuario.</p>
</div>
```

| Clase | Función |
|---|---|
| `.form-group` | Agrupa etiqueta, control, ayuda y error |
| `.form-label` | Etiqueta en negrita |
| `.form-control` | Input, select y textarea con borde y padding |
| `.form-hint` | Texto de ayuda |
| `.form-error` | Mensaje de error con icono |
| `.form-check` | Checkbox o radio con su etiqueta |
| `.form-grid` | Rejilla de campos responsive |
| `.form-actions` | Fila de botones del formulario |

Al enfocar, `.form-control` cambia el borde al color primario y añade
`box-shadow` como anillo de foco. El estado inválido se activa con
`:user-invalid` o con la clase `.is-invalid`.

### 6. Cards

```html
<article class="card">
  <div class="card__media" role="img" aria-label="Ilustración de un perro">🐕</div>
  <div class="card__body">
    <span class="badge badge--alta">Urgencia alta</span>
    <h3 class="card__title">Rocky</h3>
    <p class="card__meta">Perro mestizo · 2 años</p>
    <p class="card__text">Descripción del caso.</p>
  </div>
  <div class="card__footer">
    <span class="text-small text-muted">R-001</span>
    <a class="btn btn--outline btn--sm" href="rescates.html">Ver ficha</a>
  </div>
</article>
```

`.card` incluye `border-radius`, `box-shadow` y una elevación suave en
`:hover`. Los placeholders usan degradados CSS y emojis, sin imágenes
externas.

### 7. Badges

```html
<span class="badge badge--alta">Alta</span>
<span class="badge badge--media">Media</span>
<span class="badge badge--baja">Baja</span>

<span class="badge badge--success">Recuperado</span>
<span class="badge badge--warning">En tratamiento</span>
<span class="badge badge--danger">Crítico</span>
<span class="badge badge--info">En adopción</span>
<span class="badge badge--neutral">Sin asignar</span>
```

| Urgencia | Estado |
|---|---|
| `.badge--alta` | `.badge--success` |
| `.badge--media` | `.badge--warning` |
| `.badge--baja` | `.badge--danger` |
| | `.badge--info` / `.badge--neutral` |

---

## Accesibilidad

- Enlace **"Saltar al contenido"** visible al recibir foco.
- Todos los controles tienen `<label for>` asociado.
- `:focus-visible` con contorno o anillo visible en botones y campos.
- Errores descritos con `aria-invalid` y `aria-describedby`.
- Contraste de texto acorde a WCAG AA sobre fondos claros.
- HTML5 semántico (`header`, `nav`, `main`, `section`, `article`, `footer`).
- `prefers-reduced-motion` desactiva animaciones y desplazamiento suave.
- Emojis decorativos con `aria-hidden` o `role="img"` + `aria-label`.

## Diseño adaptable (responsive)

El layout se construye con **Flexbox** y **CSS Grid** fluidos (`auto-fit` +
`minmax`), sin anchos fijos. Sobre esa base se aplican media queries:

| Punto de quiebre | Qué cambia |
|---|---|
| `max-width: 900px` | El layout de dos columnas de las páginas interiores pasa a una columna. |
| `max-width: 760px` | La tabla de rescates se convierte en fichas apiladas con etiquetas y la barra de búsqueda ocupa todo el ancho. |
| `max-width: 640px` | Cabecera y navegación centradas; acciones del hero en columna. |
| `max-width: 480px` | Cabecera apilada, navegación a ancho completo, botones y campos con altura táctil de 44 px y acciones de formulario a ancho completo. |
| `max-width: 380px` | Navegación en cuadrícula 2×2 para evitar enlaces huérfanos. |
| `hover: none` + `pointer: coarse` | Objetivos táctiles de al menos 44 px en botones, campos y enlaces. |

Además:

- Tipografía y espaciados fluidos con `clamp()`.
- `min-height: 100dvh` para mantener el pie de página al final de la pantalla.
- Verificado en 1366 px (escritorio), 768 px (tablet), 390 px y 360 px (móvil)
  con las herramientas de desarrollador del navegador (F12).

### Cómo comprobarlo

1. Abre cualquier página (`dashboard.html`, `reportar.html` o `rescates.html`).
2. Pulsa **F12** y activa el modo dispositivo (**Ctrl + Shift + M**).
3. Prueba los anchos 360, 390, 768 y 1366 px.
4. Comprueba que no aparece desplazamiento horizontal y que la navegación,
   las tarjetas y la tabla se adaptan sin perder contenido.

## Autor

Jordan Santillán — Universidad Técnica de Manabí
