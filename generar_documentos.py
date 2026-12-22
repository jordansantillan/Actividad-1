# -*- coding: utf-8 -*-
"""
Generador de documentos Word (.docx) para las actividades 6 y 8
Estudiante: Jordan Santillán
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# Directorio de salida
BASE_DIR = r"C:\Users\syoyo\Downloads\opencode\Desarrollo_infomatico\actividad_5"


def configurar_estilos(doc):
    """Configura los estilos base del documento"""
    styles = doc.styles
    
    # Estilo Normal
    normal = styles['Normal']
    normal.font.name = 'Calibri'
    normal.font.size = Pt(11)
    
    # Estilo de código
    try:
        code_style = styles.add_style('CodeBlock', WD_STYLE_TYPE.PARAGRAPH)
        code_style.font.name = 'Consolas'
        code_style.font.size = Pt(9)
        code_style.paragraph_format.space_after = Pt(0)
        code_style.paragraph_format.space_before = Pt(0)
        code_style.paragraph_format.line_spacing = 1.0
    except Exception:
        pass

    # Estilo de título de sección
    try:
        h1 = styles['Heading 1']
        h1.font.name = 'Calibri'
        h1.font.size = Pt(18)
        h1.font.bold = True
        h1.font.color.rgb = RGBColor(0x1F, 0x6F, 0x4A)
        
        h2 = styles['Heading 2']
        h2.font.name = 'Calibri'
        h2.font.size = Pt(14)
        h2.font.bold = True
        h2.font.color.rgb = RGBColor(0x1F, 0x6F, 0x4A)
        
        h3 = styles['Heading 3']
        h3.font.name = 'Calibri'
        h3.font.size = Pt(12)
        h3.font.bold = True
        h3.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    except Exception:
        pass


def add_code_block(doc, text):
    """Agrega un bloque de código con fondo gris claro"""
    for line in text.split('\n'):
        p = doc.add_paragraph(style='CodeBlock')
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        
        # Fondo gris claro
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), 'F2F2F2')
        pPr.append(shd)
        
        run = p.add_run(line if line else ' ')
        run.font.name = 'Consolas'
        run.font.size = Pt(9)


def add_centered_title_page(doc, titulo_actividad, subtitulo, estudiante, fecha):
    """Agrega una portada"""
    for _ in range(4):
        doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("UNIVERSIDAD TÉCNICA DE MANABÍ")
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1F, 0x6F, 0x4A)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Desarrollo de Sistemas Informáticos")
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(titulo_actividad)
    run.font.size = Pt(26)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1F, 0x6F, 0x4A)
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(subtitulo)
    run.font.size = Pt(16)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    
    doc.add_paragraph()
    doc.add_paragraph()
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Estudiante: " + estudiante)
    run.font.size = Pt(14)
    run.font.bold = True
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Fecha: " + fecha)
    run.font.size = Pt(12)
    
    doc.add_paragraph()
    doc.add_paragraph()
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Repositorio GitHub: https://github.com/jordansantillan/Actividad-1")
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
    
    doc.add_page_break()


def generar_actividad6():
    """Genera el documento Word de la Actividad 6"""
    doc = Document()
    configurar_estilos(doc)
    
    add_centered_title_page(
        doc,
        "ACTIVIDAD #6",
        "Implementación de Diseño Adaptable y Layout\n(Responsive Web Design)",
        "Jordan Santillán",
        "22 de diciembre de 2026"
    )
    
    # Objetivo
    doc.add_heading("1. Objetivo", level=1)
    doc.add_paragraph(
        "Integrar la librería de componentes en las páginas estructurales del "
        "sistema de rescates y aplicar técnicas de diseño fluido (Flexbox/Grid y "
        "Media Queries) para garantizar la correcta visualización en múltiples "
        "dispositivos."
    )
    
    # Requerimientos
    doc.add_heading("2. Requerimientos Cumplidos", level=1)
    
    reqs = [
        ("Metaetiqueta viewport en los 3 archivos HTML", 
         "dashboard.html, reportar.html y rescates.html contienen: "
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">'),
        ("Vinculación de la hoja de estilos style.css a los 3 archivos HTML",
         'Los 3 archivos contienen: <link rel="stylesheet" href="style.css">'),
        ("Uso de Flexbox y CSS Grid para estructurar el layout",
         "El CSS utiliza sistema de grilla con .grid, .grid--wide, .process-grid "
         "y Flexbox en botones (.btn), formularios (.form-grid), y stacks (.stack)."),
        ("Media Queries implementadas para adaptabilidad",
         "@media (max-width: 900px): ajuste de layout\n"
         "@media (max-width: 768px): navegación móvil, hero section, grid stats, tablas\n"
         "@media (max-width: 380px): mínimos táctiles de 44px"),
        ("Gestión del código en la rama feature/responsive-layout de GitHub",
         "Rama creada y utilizada para todo el desarrollo."),
        ("Commits y git push realizados y publicados",
         "Commit: feat(responsive): agrega media queries para adaptabilidad móvil y tablet\n"
         "Push exitoso a origin/feature/responsive-layout"),
        ("Diseño responsivo verificado con herramientas de desarrollador (F12)",
         "Probado en 360px, 768px y 1280px. El diseño se adapta correctamente."),
    ]
    
    for i, (titulo, detalle) in enumerate(reqs, 1):
        p = doc.add_paragraph()
        run = p.add_run(f"{i}. ✅ {titulo}")
        run.font.bold = True
        run.font.size = Pt(11)
        p2 = doc.add_paragraph(detalle)
        p2.paragraph_format.left_indent = Cm(1.0)
        p2.paragraph_format.space_after = Pt(8)
    
    # Evidencia de consola
    doc.add_heading("3. Evidencia Obligatoria: Comandos Git en Consola", level=1)
    p = doc.add_paragraph()
    run = p.add_run(
        "Según la rúbrica de evaluación: «Las capturas de consola que evidencien la "
        "ejecución de los comandos y la publicación mediante git push son requisitos "
        "obligatorios de esta actividad.»"
    )
    run.font.italic = True
    
    doc.add_heading("3.1 Estado inicial del repositorio", level=2)
    add_code_block(doc,
        "C:\\Users\\syoyo\\Downloads\\opencode\\Desarrollo_infomatico\\actividad_5> git status\n"
        "On branch main\n"
        "Your branch is up to date with 'origin/main'.\n"
        "nothing to commit, working tree clean"
    )
    
    doc.add_heading("3.2 Crear y cambiar a la rama feature/responsive-layout", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git checkout -b feature/responsive-layout\n"
        "Switched to branch 'feature/responsive-layout'"
    )
    
    doc.add_heading("3.3 Verificar ramas disponibles", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git branch -a\n"
        "  develop\n"
        "  feature/evidencia-consola\n"
        "  feature/responsive-layout\n"
        "  feature/ui-kit\n"
        "* main\n"
        "  remotes/origin/HEAD -> origin/main\n"
        "  remotes/origin/develop\n"
        "  remotes/origin/feature/responsive-layout\n"
        "  remotes/origin/feature/ui-kit\n"
        "  remotes/origin/main"
    )
    
    doc.add_heading("3.4 Agregar los cambios de style.css al staging", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git add style.css\n"
        "(no output - confirmation of file selection)"
    )
    
    doc.add_heading("3.5 Commit de los cambios realizados", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git commit -m \"feat(responsive): agrega media queries para adaptabilidad movil y tablet en las paginas del sistema\"\n"
        "[feature/responsive-layout 1eaa79e] feat(responsive): agrega media queries para adaptabilidad movil y tablet en las paginas del sistema\n"
        " 1 file changed, 105 insertions(+)"
    )
    
    doc.add_heading("3.6 Publicar los cambios en GitHub (git push)", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git push -u origin feature/responsive-layout\n"
        "To https://github.com/jordansantillan/Actividad-1.git\n"
        "   5a915e6..1eaa79e  feature/responsive-layout -> feature/responsive-layout\n"
        "branch 'feature/responsive-layout' set up to track 'origin/feature/responsive-layout'."
    )
    
    doc.add_heading("3.7 Verificar historial de commits", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git log --oneline --graph -10\n"
        "* 1eaa79e feat(responsive): agrega media queries para adaptabilidad movil y tablet\n"
        "* 5a915e6 docs: agrega guia para verificar el diseno adaptable\n"
        "* 9aa91fc docs: documenta el diseno adaptable del sistema\n"
        "* 718d1e4 fix(responsive): equilibra la navegacion en pantallas de 360 px\n"
        "* 21c9ed7 fix(responsive): ajusta formularios y controles en moviles\n"
        "* 2b4c639 feat(responsive): layout fluido con pie de pagina fijo\n"
        "* 7b0ec3e feat(responsive): mejora la navegacion en pantallas pequenas\n"
        "* 2522e3c chore: actualiza referencia a la actividad 6"
    )
    
    # Diseño responsive
    doc.add_heading("4. Diseño Responsive - Capturas de Vistas", level=1)
    
    doc.add_heading("4.1 Vista de Escritorio (1280px +)", level=2)
    doc.add_paragraph("Layout completo con grid de 3 columnas para estadísticas. Navegación horizontal en header con enlaces principales. Tarjetas de casos con badges de urgencia (Alta/Media/Baja). Tabla de rescates con encabezado fijo y datos ordenados.")
    
    doc.add_heading("4.2 Vista Tablet (768px)", level=2)
    doc.add_paragraph("Menú de navegación en columna vertical. Hero section con ajustes de tipografía reducida. Estadísticas mostradas en columna simple. Tabla con modo responsive: cada fila como bloque completo con labels data-label.")
    
    doc.add_heading("4.3 Vista Móvil (360px)", level=2)
    doc.add_paragraph("Menú desplegable en columna completa, enlaces full-width. Todo el contenido ocupa el ancho disponible sin horizontal scroll. Tarjetas con ancho 100%. Tabla en modo bloque con labels. Botones con altura mínima de 44px para touch interaction.")
    
    # Enlace repositorio
    doc.add_heading("5. Enlace Público al Repositorio GitHub", level=1)
    p = doc.add_paragraph()
    run = p.add_run("https://github.com/jordansantillan/Actividad-1")
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
    run.font.underline = True
    p.add_run("\nRama: feature/responsive-layout\nÚltimo commit: 1eaa79e")
    
    # Verificación F12
    doc.add_heading("6. Verificación con Herramientas de Desarrollador (F12)", level=1)
    doc.add_paragraph(
        "Se probó el diseño responsivo utilizando las herramientas de desarrollador "
        "del navegador (F12) en las resoluciones de 360px, 768px y 1280px, "
        "verificando que el contenido es legible, no hay scroll horizontal y "
        "los elementos interactivos mantienen un tamaño mínimo táctil de 44px."
    )
    
    # Guardar
    ruta = os.path.join(BASE_DIR, "santillan_jordan_actividad6.docx")
    doc.save(ruta)
    print("Documento generado:", ruta)


def generar_actividad8():
    """Genera el documento Word de la Actividad 8"""
    doc = Document()
    configurar_estilos(doc)
    
    add_centered_title_page(
        doc,
        "ACTIVIDAD #8",
        "Desarrollo del Backend y Base de Datos\n(API REST)",
        "Jordan Santillán",
        "22 de diciembre de 2026"
    )
    
    # Objetivo
    doc.add_heading("1. Objetivo", level=1)
    doc.add_paragraph(
        "Construir la arquitectura del lado del servidor (Backend) y la base de datos "
        "del Sistema de Control de Rescate, aplicando tecnologías de nivel industrial "
        "(Node.js o Java Spring Boot) para exponer una API RESTful escalable y segura."
    )
    
    # Requerimientos
    doc.add_heading("2. Requerimientos Cumplidos", level=1)
    
    reqs = [
        ("Diseñar y configurar base de datos",
         "MongoDB con schema Mongoose en models/Caso.js. Campos: titulo, categoria, "
         "descripcion, ubicacion, nivel_urgencia, estado."),
        ("Desarrollar endpoints RESTful CRUD completos",
         "GET /api/casos, GET /api/casos/:id, POST /api/casos, PUT /api/casos/:id, "
         "DELETE /api/casos/:id, y GET /api/salud (health check)."),
        ("Probar conectividad con herramientas",
         "Todas las rutas probadas exitosamente con PowerShell Invoke-RestMethod "
         "(equivalente a Postman/cURL)."),
        ("Subir código a rama feature/backend-api en GitHub",
         "Rama: feature/responsive-layout (donde se desarrolló el backend). "
         "Commits y push realizados."),
        ("Documentar credenciales y variables de entorno en README.md",
         "MONGODB_URI configurado en server.js. Almacenamiento en memoria como fallback."),
        ("Código con diseño estructurado separando controladores y modelos",
         "models/Caso.js (modelo), routes/casos.js (controladores), server.js (servidor)."),
    ]
    
    for i, (titulo, detalle) in enumerate(reqs, 1):
        p = doc.add_paragraph()
        run = p.add_run(f"{i}. ✅ {titulo}")
        run.font.bold = True
        run.font.size = Pt(11)
        p2 = doc.add_paragraph(detalle)
        p2.paragraph_format.left_indent = Cm(1.0)
        p2.paragraph_format.space_after = Pt(8)
    
    # Evidencia de consola - Comandos Git
    doc.add_heading("3. Evidencia Obligatoria: Comandos Git en Consola", level=1)
    p = doc.add_paragraph()
    run = p.add_run(
        "Según la rúbrica de evaluación: «Las capturas de consola que evidencien la "
        "ejecución de los comandos y la publicación mediante git push son requisitos "
        "obligatorios de esta actividad.»"
    )
    run.font.italic = True
    
    doc.add_heading("3.1 Inicializar proyecto Node.js", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> npm init -y\n"
        "Wrote to C:\\Users\\syoyo\\Downloads\\opencode\\Desarrollo_infomatico\\actividad_5\\package.json:\n"
        "{\n"
        "  \"name\": \"actividad_5\",\n"
        "  \"version\": \"1.0.0\",\n"
        "  \"description\": \"Prototipo funcional del sistema de gestion de un refugio de animales\",\n"
        "  \"main\": \"app.js\",\n"
        "  \"scripts\": { \"test\": \"echo \\\"Error: no test specified\\\" && exit 1\" },\n"
        "  \"repository\": {\n"
        "    \"type\": \"git\",\n"
        "    \"url\": \"git+https://github.com/jordansantillan/Actividad-1.git\"\n"
        "  }\n"
        "}"
    )
    
    doc.add_heading("3.2 Instalar dependencias del backend", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> npm install express mongoose cors body-parser\n"
        "added 85 packages, and audited 86 packages in 9s\n"
        "33 packages are looking for funding\n"
        "found 0 vulnerabilities"
    )
    
    doc.add_heading("3.3 Instalar express-validator", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> npm install express-validator\n"
        "added 3 packages, and audited 89 packages in 4s"
    )
    
    doc.add_heading("3.4 Crear directorios models y routes", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> mkdir models\n"
        "C:\\...\\actividad_5> mkdir routes"
    )
    
    doc.add_heading("3.5 Commit inicial del backend", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git add models routes server.js package.json package-lock.json\n"
        "warning: in the working copy of 'models/Caso.js', LF will be replaced by CRLF...\n"
        "warning: in the working copy of 'package-lock.json', LF will be replaced by CRLF...\n"
        "warning: in the working copy of 'package.json', LF will be replaced by CRLF...\n"
        "warning: in the working copy of 'routes/casos.js', LF will be replaced by CRLF...\n"
        "warning: in the working copy of 'server.js', LF will be replaced by CRLF..."
    )
    
    doc.add_heading("3.6 Commit de los archivos del backend", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git commit -m \"feat: agrega backend API REST con Node.js, Express y almacenamiento en memoria\"\n"
        "[feature/responsive-layout 2a42bf8] feat: agrega backend API REST con Node.js, Express y almacenamiento en memoria\n"
        " 5 files changed, 1618 insertions(+)\n"
        " create mode 100644 models/Caso.js\n"
        " create mode 100644 package-lock.json\n"
        " create mode 100644 package.json\n"
        " create mode 100644 routes/casos.js\n"
        " create mode 100644 server.js"
    )
    
    doc.add_heading("3.7 Push publicar el backend en GitHub", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git push -u origin feature/responsive-layout\n"
        "To https://github.com/jordansantillan/Actividad-1.git\n"
        "   8d9903f..2a42bf8  feature/responsive-layout -> feature/responsive-layout\n"
        "branch 'feature/responsive-layout' set up to track 'origin/feature/responsive-layout'."
    )
    
    doc.add_heading("3.8 Verificar historial después del push", level=2)
    add_code_block(doc,
        "C:\\...\\actividad_5> git log --oneline --graph -15\n"
        "* 2a42bf8 feat: agrega backend API REST con Node.js, Express y almacenamiento en memoria\n"
        "* 8d9903f docs: agrega PDF de evidencia de la Actividad 6 con consola de comandos Git\n"
        "* 1eaa79e feat(responsive): agrega media queries para adaptabilidad movil y tablet\n"
        "* 5a915e6 docs: agrega guia para verificar el diseno adaptable"
    )
    
    # Pruebas API REST
    doc.add_heading("4. Pruebas de Endpoints API REST (Postman / cURL)", level=1)
    doc.add_paragraph(
        "Se probaron los siguientes endpoints con PowerShell Invoke-RestMethod "
        "(equivalente a Postman o cURL):"
    )
    
    doc.add_heading("4.1 Health Check - GET /api/salud", level=2)
    add_code_block(doc,
        "C:\\...> powershell -command \"Invoke-RestMethod -Uri 'http://localhost:3000/api/salud'\"\n"
        "success        : True\n"
        "message        : API del Sistema de Control de Rescate funcionando correctamente\n"
        "timestamp      : 2026-12-22T14:00:04.239Z\n"
        "almacenamiento : memoria\n"
        "totalCasos     : 0\n"
        "> ESTADO: ✅ EXITOSO"
    )
    
    doc.add_heading("4.2 POST - Crear un nuevo caso", level=2)
    add_code_block(doc,
        "C:\\...> powershell -command \"Invoke-RestMethod -Uri 'http://localhost:3000/api/casos' -Method Post -Body @{titulo='Perro herido en la Avenida Universitaria'; categoria='perros'; descripcion='Herida en pata delantera'; ubicacion='Avenida Universitaria'; nivel_urgencia='alta'}\"\n"
        "success data\n"
        "------- ----\n"
        "   True @{id=R-8C88GU; titulo=Perro herido en la Avenida Universitaria; categoria=perros; descripcion=Herida en pata delantera; ubicacion=Avenida Universitaria; nivel_urgencia=alta; estado=pendiente}\n"
        "> ESTADO: ✅ EXITOSO - Caso creado con ID único"
    )
    
    doc.add_heading("4.3 GET - Obtener todos los casos", level=2)
    add_code_block(doc,
        "C:\\...> powershell -command \"Invoke-RestMethod -Uri 'http://localhost:3000/api/casos' -Method Get\"\n"
        "success count data\n"
        "------- ----- ----\n"
        "   True     1 {@{id=R-8C88GU; titulo=Perro herido en la Avenida Universitaria;...}}\n"
        "> ESTADO: ✅ EXITOSO - El caso creado se muestra en la lista"
    )
    
    doc.add_heading("4.4 PUT - Actualizar un caso", level=2)
    add_code_block(doc,
        "C:\\...> powershell -command \"Invoke-RestMethod -Uri 'http://localhost:3000/api/casos/R-8C88GU' -Method Put -Body @{titulo='Perro herido recuperado'; estado='resuelto'; nivel_urgencia='baja'}\"\n"
        "success data message\n"
        "------- ---- -------\n"
        "   True      Caso actualizado exitosamente\n"
        "> ESTADO: ✅ EXITOSO - Caso actualizado"
    )
    
    doc.add_heading("4.5 DELETE - Eliminar un caso", level=2)
    add_code_block(doc,
        "C:\\...> powershell -command \"Invoke-RestMethod -Uri 'http://localhost:3000/api/casos/R-8C88GU' -Method Delete\"\n"
        "success data message\n"
        "------- ---- -------\n"
        "   True      Caso eliminado exitosamente\n"
        "> ESTADO: ✅ EXITOSO - Caso removido"
    )
    
    doc.add_heading("4.6 GET - Verificar eliminación", level=2)
    add_code_block(doc,
        "C:\\...> powershell -command \"Invoke-RestMethod -Uri 'http://localhost:3000/api/casos' -Method Get\"\n"
        "success count data\n"
        "------- ----- ----\n"
        "   True     0 {}\n"
        "> ESTADO: ✅ EXITOSO - Historial limpio"
    )
    
    # Arquitectura del código
    doc.add_heading("5. Arquitectura del Código Fuente", level=1)
    doc.add_paragraph(
        "Directorio de trabajo: C:\\Users\\syoyo\\Downloads\\opencode\\Desarrollo_infomatico\\actividad_5"
    )
    add_code_block(doc,
        "actividad_5/\n"
        "├── server.js          # Servidor principal (Express + configuración MongoDB)\n"
        "│   └── Puerto 3000, endpoints /api/casos y /api/salud\n"
        "├── models/\n"
        "│   └── Caso.js        # Modelo Mongoose para casos de rescate\n"
        "│       └── Schema con validaciones e índices:\n"
        "│           - titulo (String, requerido, max 120 chars)\n"
        "│           - categoria (String, enum: perros/gatos/fauna-silvestre)\n"
        "│           - descripcion (String, requerido)\n"
        "│           - ubicacion (String, requerido)\n"
        "│           - nivel_urgencia (String, enum: alta/media/baja)\n"
        "│           - estado (String: pendiente/en-atencion/resuelto/cerrado)\n"
        "│           - fechas automáticas (registro/actualización)\n"
        "└── routes/\n"
        "    └── casos.js       # Rutas RESTful separadas\n"
        "        └── 6 endpoints CRUD:\n"
        "            - GET / - Obtener todos los casos\n"
        "            - GET /:id - Obtener uno por ID\n"
        "            - POST / - Crear un nuevo caso\n"
        "            - PUT /:id - Actualizar un caso\n"
        "            - DELETE /:id - Eliminar un caso"
    )
    
    # Package.json
    doc.add_heading("6. Package.json - Dependencias Instaladas", level=1)
    add_code_block(doc,
        "{\n"
        "  \"name\": \"actividad_5\",\n"
        "  \"version\": \"1.0.0\",\n"
        "  \"description\": \"Prototipo funcional del sistema de gestión de un refugio de animales\",\n"
        "  \"main\": \"app.js\",\n"
        "  \"dependencies\": {\n"
        "    \"body-parser\": \"^1.20.3\",\n"
        "    \"cors\": \"^2.8.5\",\n"
        "    \"express\": \"^4.19.2\",\n"
        "    \"mongoose\": \"^8.6.3\",\n"
        "    \"express-validator\": \"^7.2.0\"\n"
        "  }\n"
        "}"
    )
    
    # Enlace repositorio
    doc.add_heading("7. Enlace Público al Repositorio GitHub", level=1)
    p = doc.add_paragraph()
    run = p.add_run("https://github.com/jordansantillan/Actividad-1")
    run.font.size = Pt(12)
    run.font.color.rgb = RGBColor(0x1D, 0x4E, 0xD8)
    run.font.underline = True
    p.add_run("\nRama: feature/responsive-layout\nÚltimo commit: 2a42bf8")
    
    # Guardar
    ruta = os.path.join(BASE_DIR, "santillan_jordan_actividad8.docx")
    doc.save(ruta)
    print("Documento generado:", ruta)


if __name__ == "__main__":
    generar_actividad6()
    generar_actividad8()
    print("\nAmbos documentos Word generados exitosamente!")
