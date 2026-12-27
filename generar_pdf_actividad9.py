# -*- coding: utf-8 -*-
"""
Generador del PDF de la Actividad #9 (Proyecto Final - SPA Angular).
Estudiante: Jordan Santillan
Salida: santillan_jordan_actividad9.pdf
"""
import os
from xml.sax.saxutils import escape

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image,
    KeepTogether,
    NextPageTemplate,
    PageTemplate,
    PageBreak,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
    XPreformatted,
)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon

BASE = r"C:\Users\syoyo\Downloads\opencode\Desarrollo_infomatico\actividad_5"
EVID = os.path.join(BASE, "evidencias_actividad9")
OUT = os.path.join(BASE, "santillan_jordan_actividad9.pdf")

URL_FRONT_REPO = "https://github.com/jordansantillan/Actividad-1/tree/main/sistema-rescue-frontend"
URL_BACK_REPO = "https://github.com/jordansantillan/Actividad-1/tree/main"
URL_REPO = "https://github.com/jordansantillan/Actividad-1"
URL_WEB = "https://sistema-rescue-frontend.vercel.app/dashboard"
URL_API = "https://sistema-rescue-api.onrender.com/api/salud"
URL_API_CASOS = "https://sistema-rescue-api.onrender.com/api/casos"

# ---------------------------------------------------------------- fuentes
FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Calibri", os.path.join(FONT_DIR, "calibri.ttf")))
pdfmetrics.registerFont(TTFont("Calibri-Bold", os.path.join(FONT_DIR, "calibrib.ttf")))
pdfmetrics.registerFont(TTFont("Calibri-Italic", os.path.join(FONT_DIR, "calibrii.ttf")))
pdfmetrics.registerFont(TTFont("Calibri-BoldItalic", os.path.join(FONT_DIR, "calibriz.ttf")))
pdfmetrics.registerFont(TTFont("Consolas", os.path.join(FONT_DIR, "consola.ttf")))
pdfmetrics.registerFont(TTFont("Consolas-Bold", os.path.join(FONT_DIR, "consolab.ttf")))
pdfmetrics.registerFontFamily(
    "Calibri",
    normal="Calibri",
    bold="Calibri-Bold",
    italic="Calibri-Italic",
    boldItalic="Calibri-BoldItalic",
)
pdfmetrics.registerFontFamily("Consolas", normal="Consolas", bold="Consolas-Bold")

# ---------------------------------------------------------------- colores
GREEN = HexColor("#1F6F4A")
GREEN_DARK = HexColor("#143026")
GREEN_SOFT = HexColor("#EAF4EE")
GREEN_SOFT2 = HexColor("#F4FAF7")
BORDER = HexColor("#D5E5DC")
TEXT = HexColor("#334155")
GREY = HexColor("#64748B")
BLUE = HexColor("#1D4ED8")
AMBER = HexColor("#B45309")
AMBER_BG = HexColor("#FEF3C7")
WHITE = colors.white

PAGE_W, PAGE_H = A4
MARGIN_L = MARGIN_R = 60
MARGIN_T = 66
MARGIN_B = 54
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

# ---------------------------------------------------------------- estilos
ss = getSampleStyleSheet()
S = {}
S["Body"] = ParagraphStyle(
    "Body", fontName="Calibri", fontSize=9.7, leading=13.6, textColor=TEXT,
    alignment=TA_JUSTIFY, spaceAfter=5,
)
S["BodyLeft"] = ParagraphStyle("BodyLeft", parent=S["Body"], alignment=TA_LEFT)
S["H1"] = ParagraphStyle(
    "H1", fontName="Calibri-Bold", fontSize=16.5, leading=20, textColor=GREEN,
    spaceBefore=2, spaceAfter=7, keepWithNext=1,
)
S["H2"] = ParagraphStyle(
    "H2", fontName="Calibri-Bold", fontSize=12.0, leading=15, textColor=GREEN,
    spaceBefore=9, spaceAfter=4, keepWithNext=1,
)
S["H3"] = ParagraphStyle(
    "H3", fontName="Calibri-Bold", fontSize=10.5, leading=13, textColor=GREEN_DARK,
    spaceBefore=6, spaceAfter=3, keepWithNext=1,
)
S["Small"] = ParagraphStyle(
    "Small", fontName="Calibri", fontSize=8.3, leading=10.8, textColor=GREY,
)
S["Caption"] = ParagraphStyle(
    "Caption", fontName="Calibri-Italic", fontSize=8.3, leading=10.8, textColor=GREY,
    alignment=TA_CENTER, spaceBefore=3, spaceAfter=8,
)
S["TableHead"] = ParagraphStyle(
    "TableHead", fontName="Calibri-Bold", fontSize=8.2, leading=10.2, textColor=WHITE,
)
S["Cell"] = ParagraphStyle(
    "Cell", fontName="Calibri", fontSize=8.2, leading=10.2, textColor=HexColor("#1F2937"),
)
S["CellBold"] = ParagraphStyle(
    "CellBold", fontName="Calibri-Bold", fontSize=8.2, leading=10.2, textColor=HexColor("#1F2937"),
)
S["CellCenter"] = ParagraphStyle("CellCenter", parent=S["Cell"], alignment=TA_CENTER)
S["CellStatusOk"] = ParagraphStyle(
    "CellStatusOk", fontName="Calibri-Bold", fontSize=7.8, leading=9.6,
    textColor=HexColor("#166534"), alignment=TA_CENTER,
)
S["CellStatusPending"] = ParagraphStyle(
    "CellStatusPending", fontName="Calibri-Bold", fontSize=7.8, leading=9.6,
    textColor=HexColor("#92400E"), alignment=TA_CENTER,
)
S["Code"] = ParagraphStyle(
    "Code", fontName="Consolas", fontSize=7.15, leading=9.15,
    textColor=HexColor("#1F2937"),
)
S["MetaLabel"] = ParagraphStyle(
    "MetaLabel", fontName="Calibri-Bold", fontSize=8.6, leading=10.8, textColor=GREEN_DARK,
)
S["MetaValue"] = ParagraphStyle(
    "MetaValue", fontName="Calibri", fontSize=8.6, leading=10.8, textColor=HexColor("#1F2937"),
    splitLongWords=1,
)
S["LinkCell"] = ParagraphStyle(
    "LinkCell", fontName="Calibri", fontSize=8.0, leading=10.4, textColor=HexColor("#1F2937"),
    splitLongWords=1,
)

# ---------------------------------------------------------------- helpers
_flow = []


def add(*flowables):
    for f in flowables:
        _flow.append(f)


def p(text, style="Body"):
    return Paragraph(text, S[style])


def h1(text):
    return Paragraph(text, S["H1"])


def h2(text):
    return Paragraph(text, S["H2"])


def h3(text):
    return Paragraph(text, S["H3"])


def link(url, label=None):
    return '<a href="%s"><font color="#1D4ED8"><u>%s</u></font></a>' % (url, label or url)


def code_block(code, font_size=7.15, leading=9.15):
    style = ParagraphStyle(
        "CodeBlockDynamic", parent=S["Code"], fontSize=font_size, leading=leading,
    )
    block = XPreformatted(escape(code.strip("\n"), {'"': '"'}), style)
    t = Table([[block]], colWidths=[CONTENT_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F6F8FA")),
        ("BOX", (0, 0), (-1, -1), 0.6, HexColor("#DCE5E0")),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def callout(text, bg=GREEN_SOFT, line=GREEN, text_color=TEXT, size=9.0, leading=12.4):
    st = ParagraphStyle(
        "Callout", fontName="Calibri", fontSize=size, leading=leading, textColor=text_color,
    )
    t = Table([[Paragraph(text, st)]], colWidths=[CONTENT_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.5, BORDER),
        ("LINEBEFORE", (0, 0), (0, -1), 3, line),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def table(data, col_widths, header=True, font_size=8.2, leading=10.2,
          align_center_cols=(), extra_style=None, zebra=True, head_bg=GREEN,
          first_col_bold=False):
    rows = []
    for r, row in enumerate(data):
        cells = []
        for c, val in enumerate(row):
            if isinstance(val, Paragraph):
                cells.append(val)
                continue
            if header and r == 0:
                st = ParagraphStyle(
                    "th_%d" % c, parent=S["TableHead"], fontSize=font_size, leading=leading,
                    alignment=TA_CENTER if c in align_center_cols else TA_LEFT,
                )
            else:
                base = S["CellBold"] if (first_col_bold and c == 0) else S["Cell"]
                st = ParagraphStyle(
                    "td_%d_%d" % (r, c), parent=base, fontSize=font_size, leading=leading,
                    alignment=TA_CENTER if c in align_center_cols else TA_LEFT,
                )
            cells.append(Paragraph(str(val), st))
        rows.append(cells)

    t = Table(rows, colWidths=col_widths, repeatRows=1 if header else 0)
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.6),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
    ]
    if header:
        cmds += [
            ("BACKGROUND", (0, 0), (-1, 0), head_bg),
            ("VALIGN", (0, 0), (-1, 0), "MIDDLE"),
        ]
    start = 1 if header else 0
    if zebra:
        for r in range(start, len(rows)):
            if (r - start) % 2 == 1:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F7FBF9")))
    if extra_style:
        cmds += extra_style
    t.setStyle(TableStyle(cmds))
    return t


def figure_parts(filename, caption, width_cm=13.8):
    path = os.path.join(EVID, filename)
    with PILImage.open(path) as im:
        wpx, hpx = im.size
    w = width_cm * cm
    h = w * hpx / wpx
    img = Image(path, width=w, height=h)
    img.hAlign = "CENTER"
    return [img, Paragraph(caption, S["Caption"])]


def figure(filename, caption, width_cm=13.8):
    return KeepTogether(figure_parts(filename, caption, width_cm))


# ---------------------------------------------------------------- diagramas
def cover_diagram():
    W, H = CONTENT_W, 88
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, rx=8, ry=8, fillColor=GREEN_SOFT2, strokeColor=BORDER, strokeWidth=0.7))

    def box(x, w, title, l1, l2, fill=WHITE, stroke=HexColor("#9AC7B1"), title_color=GREEN,
            text_color=HexColor("#1F2937")):
        bw, bh = w, 54
        y = (H - bh) / 2
        d.add(Rect(x, y, bw, bh, rx=6, ry=6, fillColor=fill, strokeColor=stroke, strokeWidth=0.9))
        cx = x + bw / 2
        d.add(String(cx, y + bh - 17, title, fontName="Calibri-Bold", fontSize=8.4,
                     fillColor=title_color, textAnchor="middle"))
        d.add(String(cx, y + bh - 30, l1, fontName="Calibri", fontSize=7.0,
                     fillColor=text_color, textAnchor="middle"))
        if l2:
            d.add(String(cx, y + bh - 40, l2, fontName="Calibri", fontSize=7.0,
                         fillColor=text_color, textAnchor="middle"))

    def arrow(x1, x2, y, label_top="", label_bottom=""):
        d.add(Line(x1, y, x2 - 4, y, strokeColor=GREEN, strokeWidth=1.1))
        d.add(Polygon([x2, y, x2 - 5, y + 2.6, x2 - 5, y - 2.6], fillColor=GREEN, strokeColor=GREEN))
        cx = (x1 + x2) / 2
        if label_top:
            d.add(String(cx, y + 5, label_top, fontName="Calibri-Bold", fontSize=6.3,
                         fillColor=GREEN, textAnchor="middle"))
        if label_bottom:
            d.add(String(cx, y - 10, label_bottom, fontName="Calibri", fontSize=6.3,
                         fillColor=GREY, textAnchor="middle"))

    box(12, 126, "CLIENTE", "SPA Angular 22", "Vercel · HTTPS")
    box(180, 128, "API REST", "Node.js + Express", "Render · Oregon", fill=GREEN, stroke=GREEN,
        title_color=WHITE, text_color=WHITE)
    box(347, 116, "BASE DE DATOS", "MongoDB Atlas", "sistema-rescate")
    arrow(138, 180, 44, "HTTPS / JSON", "HttpClient")
    arrow(308, 347, 44, "Mongoose", "TLS")
    return d


def deployment_diagram():
    W, H = CONTENT_W, 102
    d = Drawing(W, H)
    d.add(Rect(0, 0, W, H, rx=8, ry=8, fillColor=HexColor("#FAFCFB"), strokeColor=BORDER, strokeWidth=0.7))

    def box(x, w, title, lines, fill=WHITE, stroke=HexColor("#9AC7B1"), title_color=GREEN,
            text_color=HexColor("#1F2937")):
        bh = 66
        y = (H - bh) / 2
        d.add(Rect(x, y, w, bh, rx=6, ry=6, fillColor=fill, strokeColor=stroke, strokeWidth=0.9))
        cx = x + w / 2
        d.add(String(cx, y + bh - 16, title, fontName="Calibri-Bold", fontSize=8.0,
                     fillColor=title_color, textAnchor="middle"))
        yy = y + bh - 28
        for ln in lines:
            d.add(String(cx, yy, ln, fontName="Calibri", fontSize=6.6,
                         fillColor=text_color, textAnchor="middle"))
            yy -= 9.5

    def arrow(x1, x2, y, label):
        d.add(Line(x1, y, x2 - 4, y, strokeColor=GREEN, strokeWidth=1.1))
        d.add(Polygon([x2, y, x2 - 5, y + 2.6, x2 - 5, y - 2.6], fillColor=GREEN, strokeColor=GREEN))
        cx = (x1 + x2) / 2
        d.add(String(cx, y + 5, label, fontName="Calibri-Bold", fontSize=6.1,
                     fillColor=GREEN, textAnchor="middle"))

    box(8, 90, "USUARIO", ["Navegador web", "PC o móvil"])
    box(122, 118, "FRONTEND · VERCEL", ["SPA Angular 22", "HTML/CSS/TS", "rewrites /api/*"], fill=GREEN,
        stroke=GREEN, title_color=WHITE, text_color=WHITE)
    box(264, 118, "BACKEND · RENDER", ["API REST Express", "Web Service Free", "Oregón (US West)"])
    box(406, 61, "ATLAS", ["M0 Free", "sistema-rescate", "casos"], fill=WHITE)
    arrow(98, 122, 51, "HTTPS")
    arrow(240, 264, 51, "/api/*")
    arrow(382, 406, 51, "TLS")
    return d


# ---------------------------------------------------------------- cabeceras / pie
ACTIVITY_HEADER = "ACTIVIDAD #9  ·  PROYECTO FINAL  ·  SPA ANGULAR"
AUTHOR_HEADER = "Jordan Santillán  ·  UTM  ·  Enero 2027"


def draw_cover_decor(canv, doc):
    canv.saveState()
    # barra verde izquierda
    canv.setFillColor(GREEN)
    canv.rect(0, 0, 18, PAGE_H, stroke=0, fill=1)
    # franja inferior
    canv.setFillColor(HexColor("#DCEFE4"))
    canv.rect(18, 0, PAGE_W - 18, 11, stroke=0, fill=1)
    canv.setStrokeColor(HexColor("#B9DCC8"))
    canv.setLineWidth(0.8)
    canv.line(18, 11, PAGE_W, 11)
    # circulos decorativos superiores derechos
    canv.setFillColor(HexColor("#E7F3EC"))
    canv.circle(PAGE_W - 26, PAGE_H - 18, 94, stroke=0, fill=1)
    canv.setFillColor(HexColor("#D9EDE2"))
    canv.circle(PAGE_W - 74, PAGE_H - 6, 46, stroke=0, fill=1)
    canv.restoreState()


def draw_header_footer(canv, doc):
    canv.saveState()
    canv.setFont("Calibri-Bold", 7.8)
    canv.setFillColor(GREEN)
    canv.drawString(MARGIN_L, PAGE_H - 40, ACTIVITY_HEADER)
    canv.setFont("Calibri", 7.8)
    canv.setFillColor(GREY)
    canv.drawRightString(PAGE_W - MARGIN_R, PAGE_H - 40, AUTHOR_HEADER)
    canv.setStrokeColor(BORDER)
    canv.setLineWidth(0.7)
    canv.line(MARGIN_L, PAGE_H - 47, PAGE_W - MARGIN_R, PAGE_H - 47)

    canv.line(MARGIN_L, 42, PAGE_W - MARGIN_R, 42)
    canv.setFont("Calibri", 7.4)
    canv.setFillColor(GREY)
    canv.drawString(MARGIN_L, 31, "Sistema de Control de Rescate — Actividad 9 · Angular + API REST + MongoDB Atlas")
    canv.restoreState()


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        canvas.Canvas.__init__(self, *args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, total):
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Calibri", 7.4)
            self.setFillColor(GREY)
            self.drawRightString(PAGE_W - MARGIN_R, 31, "Página %d de %d" % (self._pageNumber, total))
            self.restoreState()


# ================================================================ PORTADA
def build_cover():
    add(Spacer(1, 10))
    add(Paragraph("UNIVERSIDAD TÉCNICA DE MANABÍ", ParagraphStyle(
        "CoverUni", fontName="Calibri-Bold", fontSize=14.5, leading=17, textColor=GREEN,
        alignment=TA_CENTER)))
    add(Paragraph("Carrera de Desarrollo de Sistemas Informáticos", ParagraphStyle(
        "CoverCarrera", fontName="Calibri", fontSize=10.2, leading=13, textColor=GREY,
        alignment=TA_CENTER)))
    add(Paragraph("Unidad 4 · Desarrollo de sistemas y bases de datos", ParagraphStyle(
        "CoverUnidad", fontName="Calibri", fontSize=10.2, leading=13, textColor=GREY,
        alignment=TA_CENTER)))
    add(Spacer(1, 16))

    badge = Table([[Paragraph("ACTIVIDAD #9", ParagraphStyle(
        "Badge", fontName="Calibri-Bold", fontSize=11, leading=13, textColor=WHITE,
        alignment=TA_CENTER))]], colWidths=[130])
    badge.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), GREEN),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    badge.hAlign = "CENTER"
    add(badge)
    add(Spacer(1, 12))

    add(Paragraph("Proyecto Final: Aplicación SPA con Angular", ParagraphStyle(
        "CoverTitle", fontName="Calibri-Bold", fontSize=23, leading=27,
        textColor=GREEN_DARK, alignment=TA_CENTER)))
    add(Paragraph("Refugio Huellitas — Consumo de la API REST de la Actividad 8", ParagraphStyle(
        "CoverSub", fontName="Calibri-Bold", fontSize=12.2, leading=15,
        textColor=GREEN, alignment=TA_CENTER)))
    add(Paragraph(
        "SPA modularizada · Integración HTTP asíncrona · Despliegue en la nube (Vercel · Render · MongoDB Atlas)",
        ParagraphStyle("CoverItalic", fontName="Calibri-Italic", fontSize=9.6, leading=12,
                       textColor=GREY, alignment=TA_CENTER)))
    add(Spacer(1, 12))
    add(cover_diagram())
    add(Spacer(1, 13))

    meta = [
        ("Estudiante", "Jordan Santillán"),
        ("Asignatura", "Desarrollo de Sistemas Informáticos"),
        ("Unidad", "4. Desarrollo de sistemas y bases de datos"),
        ("Fecha de entrega", "11 de enero de 2027"),
        ("Repositorio Front", link(URL_FRONT_REPO, "github.com/jordansantillan/Actividad-1 · sistema-rescue-frontend")),
        ("Repositorio Back", link(URL_BACK_REPO, "github.com/jordansantillan/Actividad-1 · raíz (API REST)")),
        ("Sistema público", link(URL_WEB, "sistema-rescue-frontend.vercel.app/dashboard")),
        ("API pública", link(URL_API, "sistema-rescue-api.onrender.com/api/salud")),
        ("Video de sustentación", '<font color="#B45309"><b>PENDIENTE</b></font> — se agregará el enlace cuando se publique el video'),
        ("Archivo", "santillan_jordan_actividad9.pdf"),
    ]
    rows = [[Paragraph(k, S["MetaLabel"]), Paragraph(v, S["MetaValue"])] for k, v in meta]
    mt = Table(rows, colWidths=[118, CONTENT_W - 118 - 58], hAlign="CENTER")
    cmds = [
        ("BACKGROUND", (0, 0), (0, -1), HexColor("#EDF6F1")),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 3.2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
    ]
    # resaltar fila del video (índice 8)
    cmds += [("BACKGROUND", (1, 8), (1, 8), AMBER_BG)]
    mt.setStyle(TableStyle(cmds))
    add(mt)
    add(Spacer(1, 8))
    add(Paragraph(
        "Documento PDF con enlaces clicables al repositorio de GitHub (frontend y backend), al sistema desplegado en Vercel "
        "y a la API pública en Render, además de capturas reales de la SPA en producción. El enlace del video de sustentación "
        "se incorporará cuando esté publicado.",
        ParagraphStyle("CoverFoot", fontName="Calibri-Italic", fontSize=8.0, leading=10.4,
                       textColor=GREY, alignment=TA_CENTER)))
    add(NextPageTemplate("Body"), PageBreak())


# ================================================================ 1. RUBRICA
def build_section1():
    add(h1("1. Resumen de cumplimiento de la rúbrica"))
    add(p(
        "La presente entrega corresponde a la <b>Actividad #9: Proyecto Final</b> de la Unidad 4. Consiste en una "
        "aplicación web de una sola página (<b>SPA</b>) desarrollada con <b>Angular 22</b> que consume de forma "
        "asíncrona la <b>API REST construida en la Actividad #8</b> (Node.js + Express + MongoDB) y que fue desplegada "
        "íntegramente en servicios en la nube: <b>Vercel</b> para el frontend, <b>Render</b> para el backend y "
        "<b>MongoDB Atlas</b> para la base de datos. Todo el código fuente se publicó en el repositorio "
        + link(URL_REPO) + " (rama <b>main</b>, commit <b>d084717</b>; además se conserva la rama "
        "<b>feature/backend-api</b>)."
    ))

    head = ["#", "Requisito de la actividad", "Evidencia entregada", "Estado"]
    ok = Paragraph("CUMPLE", S["CellStatusOk"])
    pend = Paragraph("PENDIENTE", S["CellStatusPending"])
    ok_star = Paragraph("CUMPLE*", S["CellStatusOk"])

    rows = [
        head,
        ["1",
         "Desarrollar una SPA con Angular modularizada en Dashboard, Formulario y Lista.",
         "SPA Angular 22.3.2 con componentes <i>standalone</i> y carga diferida (<i>lazy loading</i>): "
         "<b>DashboardComponent</b> (<code>/dashboard</code>), <b>FormularioComponent</b> (<code>/reportar</code> y "
         "<code>/editar/:id</code>) y <b>ListaComponent</b> (<code>/rescates</code>). Cada módulo tiene su plantilla HTML, "
         "lógica TypeScript y estilos propios (sección 3; capturas en la sección 6).", ok],
        ["2",
         "Integrar la API REST de la Actividad 8 mediante peticiones HTTP asíncronas.",
         "<b>CasosService</b> inyecta <code>HttpClient</code> y expone Observables de RxJS para GET, POST, PUT y DELETE "
         "sobre <code>/api/salud</code> y <code>/api/casos</code>. El dashboard combina ambas llamadas con "
         "<code>forkJoin</code>; el formulario crea y edita casos; la lista filtra y elimina (secciones 3 y 4).", ok],
        ["3",
         "Desplegar el frontend, el backend y la base de datos en la nube, sin depender de una base local.",
         "Frontend en Vercel, backend Express en Render y base de datos en MongoDB Atlas (clúster <b>Jordania</b>, base "
         "<b>sistema-rescate</b>). <code>GET /api/salud</code> responde <code>\"baseDatos\":\"MongoDB\"</code> y "
         "<code>GET /api/casos</code> responde <code>\"fuente\":\"mongodb\"</code> con 3 casos almacenados (sección 5).", ok],
        ["4",
         "Publicar una URL pública del sistema.",
         link(URL_WEB, "sistema-rescue-frontend.vercel.app/dashboard") +
         " — verificado con respuesta HTTP 200 en <code>/</code>, <code>/dashboard</code>, <code>/rescates</code> y "
         "en el proxy <code>/api/casos</code> (sección 5.4).", ok],
        ["5",
         "Grabar un video público de 5 a 10 minutos con rostro, explicación del código, arquitectura y demostración en vivo.",
         "Guion y estructura sugeridos en la sección 7. El video está pendiente de grabación y publicación; el enlace se "
         "incorporará a este documento y a la portada cuando esté disponible. <b>El video es obligatorio: su ausencia "
         "anula la calificación de la actividad.</b>", pend],
        ["6",
         "Entregar el PDF con las URLs de GitHub Front/Back, la URL pública y el video.",
         "Este documento incluye los enlaces clicables a los repositorios de frontend y backend, la URL pública del "
         "sistema, la URL de la API y el apartado para el enlace del video. El enlace del video se completa al publicarlo.", ok_star],
    ]
    extra = [
        ("BACKGROUND", (3, 1), (3, 4), HexColor("#DCFCE7")),
        ("BACKGROUND", (3, 5), (3, 5), AMBER_BG),
        ("BACKGROUND", (3, 6), (3, 6), HexColor("#DCFCE7")),
        ("ALIGN", (3, 0), (3, -1), "CENTER"),
        ("VALIGN", (3, 0), (3, -1), "MIDDLE"),
    ]
    add(table(rows, [16, 120, 273, 66], align_center_cols=(0,), extra_style=extra))
    add(Spacer(1, 5))
    add(p(
        "<b>Resultado:</b> los 6 criterios están cubiertos. Cinco se verificaron en línea (código, integración, despliegue, "
        "URL pública y documento) y el enlace del video queda pendiente de publicación. *El criterio 6 se cumple con este "
        "documento; el enlace del video se añade en cuanto se publique."
    ))

    add(h2("1.1 Enlaces de entrega"))
    rows2 = [
        ["Recurso", "URL"],
        ["Repositorio Frontend (GitHub)", link(URL_FRONT_REPO)],
        ["Repositorio Backend (GitHub)", link(URL_BACK_REPO)],
        ["Sistema público (Vercel)", link(URL_WEB)],
        ["API pública (Render)", link(URL_API)],
        ["Video de sustentación", '<font color="#B45309"><b>PENDIENTE</b></font> — pegar aquí el enlace público de YouTube cuando se publique'],
    ]
    t2 = table(rows2, [122, CONTENT_W - 122], first_col_bold=True)
    t2.setStyle(TableStyle([("BACKGROUND", (0, 5), (-1, 5), AMBER_BG)]))
    add(t2)


# ================================================================ 2. ARQUITECTURA
def build_section2():
    add(PageBreak())
    add(h1("2. Arquitectura del sistema y tecnologías"))
    add(p(
        "El sistema se diseñó como una arquitectura de <b>tres capas desacopladas</b> que se comunican únicamente por "
        "HTTP/HTTPS con mensajes JSON. El frontend (SPA Angular) se publica en Vercel; el backend (API REST de la "
        "Actividad 8) se ejecuta en Render; y la persistencia se delega en MongoDB Atlas. Ninguna capa depende de "
        "<code>localhost</code> en producción."
    ))
    add(Spacer(1, 2))
    adm = deployment_diagram()
    adm.hAlign = "CENTER"
    add(KeepTogether([adm, Paragraph(
        "Figura A — Arquitectura de despliegue: navegador → Vercel (SPA Angular) → Render (API REST) → MongoDB Atlas.",
        S["Caption"])]))
    add(p(
        "El navegador solo conoce la URL de Vercel. La SPA llama a <code>/api/...</code> en su propio dominio y "
        "<code>vercel.json</code> reenvía esas peticiones al backend de Render; así se evitan problemas de CORS y la URL "
        "del backend queda centralizada en una sola regla de configuración. Render, a su vez, se conecta a Atlas mediante "
        "Mongoose y TLS usando la cadena <code>MONGODB_URI</code> guardada como variable de entorno."
    ))

    add(h2("2.1 Tecnologías y entorno utilizado"))
    rows = [
        ["Componente", "Tecnología / versión", "Uso en el proyecto"],
        ["Frontend", "Angular 22.3.2 · TypeScript 6.0 · RxJS 7.8 · HTML5/CSS3",
         "SPA con componentes standalone, signals, computed, Reactive Forms, router con lazy loading y HttpClient con Fetch."],
        ["Backend (Actividad 8)", "Node.js 26.15 · Express 5.3.0 · Mongoose 9.13.6 · express-validator 7.3.2",
         "API REST con rutas /api/salud y /api/casos (CRUD), validaciones y conexión a MongoDB."],
        ["Base de datos", "MongoDB Atlas (clúster gratuito M0 «Jordania»)",
         "Base <b>sistema-rescate</b>, colección <b>casos</b>; persistencia en la nube sin servidor local."],
        ["Despliegue frontend", "Vercel (plan Hobby)", "Build Angular, entrega estática y rewrite de /api/* hacia Render."],
        ["Despliegue backend", "Render Web Service (plan Free, Oregón)", "Ejecuta server.js con npm start y variable MONGODB_URI."],
        ["Control de versiones", "Git + GitHub", "Repositorio Actividad-1; rama main (d084717) y rama feature/backend-api (6963007)."],
        ["Pruebas", "Navegador (E2E manual) · Playwright/Edge · Python urllib",
         "Ciclo crear-editar-eliminar local y verificación HTTP de las URLs públicas (sección 6)."],
    ]
    add(table(rows, [88, 154, CONTENT_W - 88 - 154]))

    add(h2("2.2 Flujo de una petición en producción"))
    pasos = [
        "<b>1.</b> El usuario abre <code>https://sistema-rescue-frontend.vercel.app/dashboard</code>. Vercel entrega el "
        "<code>index.html</code> y los bundles de Angular; la regla de fallback SPA devuelve <code>index.html</code> para "
        "cualquier ruta (<code>/dashboard</code>, <code>/rescates</code>, <code>/editar/:id</code>).",
        "<b>2.</b> El router de Angular carga de forma diferida el componente correspondiente y este invoca a "
        "<b>CasosService</b>.",
        "<b>3.</b> <b>CasosService</b> usa <code>HttpClient</code> para lanzar peticiones asíncronas. En el dashboard, "
        "<code>forkJoin</code> ejecuta en paralelo <code>GET /api/salud</code> y <code>GET /api/casos</code>. En "
        "producción <code>environment.apiUrl</code> es <code>«/api»</code>.",
        "<b>4.</b> Vercel reenvía <code>/api/*</code> a <code>https://sistema-rescue-api.onrender.com/api/*</code> según "
        "<code>vercel.json</code>.",
        "<b>5.</b> Express valida la ruta, el controlador de la Actividad 8 ejecuta la consulta con Mongoose y este se "
        "comunica con MongoDB Atlas mediante TLS.",
        "<b>6.</b> La API responde JSON (<code>success</code>, <code>data</code>, <code>count</code>, <code>fuente</code>). "
        "Angular actualiza los <b>signals</b> y los <b>computed</b> recalculan las tarjetas, la tabla y el estado de la API "
        "sin recargar la página.",
    ]
    for x in pasos:
        add(p(x))

    add(h2("2.3 Entornos de ejecución (desarrollo vs. producción)"))
    rows = [
        ["Aspecto", "Desarrollo local", "Producción (nube)"],
        ["URL base de la API", "<code>http://localhost:3000/api</code>", "<code>/api</code> → rewrite a Render"],
        ["Archivo de entorno", "<code>src/environments/environment.ts</code>", "<code>src/environments/environment.production.ts</code> (fileReplacements)"],
        ["Backend", "Express en el puerto 3000 de la PC", "Render Web Service (Oregón)"],
        ["Base de datos", "MongoDB local o respaldo en memoria", "MongoDB Atlas (clúster Jordania, M0)"],
    ]
    add(table(rows, [92, 184, CONTENT_W - 92 - 184]))
    add(Spacer(1, 4))
    add(code_block(
        "// src/environments/environment.ts (desarrollo)\n"
        "export const environment = {\n"
        "  production: false,\n"
        "  apiUrl: 'http://localhost:3000/api',\n"
        "};\n\n"
        "// src/environments/environment.production.ts (producción)\n"
        "export const environment = {\n"
        "  production: true,\n"
        "  apiUrl: '/api',\n"
        "};"
    ))


# ================================================================ 3. MODULOS
def build_section3():
    add(h1("3. Módulos de la SPA (Dashboard, Formulario y Lista)"))
    add(p(
        "La aplicación se organizó en tres módulos funcionales independientes, cada uno con su componente, plantilla y "
        "estilos. Las rutas se declararon con <code>loadComponent</code>, por lo que Angular descarga cada módulo solo "
        "cuando el usuario lo visita (carga diferida). La cáscara (<code>app.html</code>) contiene la cabecera con "
        "navegación activa, el <code>router-outlet</code>, un enlace «saltar al contenido» accesible y el pie de página."
    ))
    rows = [
        ["Ruta", "Componente", "Responsabilidad", "Endpoints que consume"],
        ["<code>/dashboard</code>", "DashboardComponent",
         "Panel de control: tarjetas de estadísticas en vivo, estado de la API REST y últimos 3 casos registrados.",
         "<code>GET /api/salud</code><br/><code>GET /api/casos</code>"],
        ["<code>/reportar</code>", "FormularioComponent",
         "Formulario reactivo para registrar un caso nuevo con validaciones y mensajes de error.",
         "<code>POST /api/casos</code>"],
        ["<code>/editar/:id</code>", "FormularioComponent",
         "Reutiliza el formulario en modo edición: carga el caso, rellena los campos y guarda cambios.",
         "<code>GET /api/casos/:id</code><br/><code>PUT /api/casos/:id</code>"],
        ["<code>/rescates</code>", "ListaComponent",
         "Listado completo con búsqueda por texto, filtros por categoría, urgencia y estado, edición y eliminación con confirmación.",
         "<code>GET /api/casos</code><br/><code>DELETE /api/casos/:id</code>"],
        ["<code>**</code>", "—", "Cualquier ruta desconocida redirige a <code>/dashboard</code>.", "—"],
    ]
    add(table(rows, [58, 92, 190, 135], font_size=8.0, leading=10.0))

    add(h2("3.1 Dashboard (panel de control)"))
    add(p(
        "El componente mantiene <b>signals</b> para los casos, la salud de la API, el estado de carga y el error. A partir "
        "del arreglo de casos define <b>computed</b> para total, pendientes, en atención, resueltos, urgentes activos y "
        "recientes. Al iniciarse ejecuta <code>forkJoin</code> con <code>GET /api/salud</code> (protegido con "
        "<code>catchError(() =&gt; of(null))</code> para que una caída del chequeo de salud no bloquee el panel) y "
        "<code>GET /api/casos</code>. La plantilla muestra las tarjetas de indicadores, el estado de la API con etiquetas "
        "«API en línea» y «Base de datos: MongoDB», y los tres casos más recientes."
    ))
    add(code_block(
        "readonly salud = signal<SaludApi | null>(null);\n"
        "readonly casos = signal<Caso[]>([]);\n"
        "readonly cargando = signal(true);\n"
        "readonly error = signal<string | null>(null);\n\n"
        "readonly total = computed(() => this.casos().length);\n"
        "readonly enAtencion = computed(\n"
        "  () => this.casos().filter((caso) => caso.estado === 'en-atencion').length,\n"
        ");\n"
        "readonly urgentes = computed(\n"
        "  () => this.casos().filter(\n"
        "    (caso) => caso.nivel_urgencia === 'alta'\n"
        "      && caso.estado !== 'resuelto' && caso.estado !== 'cerrado',\n"
        "  ).length,\n"
        ");\n"
        "readonly recientes = computed(() => this.casos().slice(0, 3));\n\n"
        "cargar(): void {\n"
        "  this.cargando.set(true);\n"
        "  this.error.set(null);\n"
        "  forkJoin({\n"
        "    salud: this.casosService.obtenerSalud().pipe(catchError(() => of(null))),\n"
        "    respuesta: this.casosService.obtenerCasos(),\n"
        "  }).subscribe({\n"
        "    next: ({ salud, respuesta }) => {\n"
        "      this.salud.set(salud);\n"
        "      this.casos.set(respuesta.data ?? []);\n"
        "      this.cargando.set(false);\n"
        "    },\n"
        "    error: (error: unknown) => {\n"
        "      this.error.set(extraerMensajeError(error));\n"
        "      this.cargando.set(false);\n"
        "    },\n"
        "  });\n"
        "}"
    ))

    add(h2("3.2 Formulario (registrar y editar)"))
    add(p(
        "El mismo componente atiende la creación (<code>/reportar</code>) y la edición (<code>/editar/:id</code>). Usa "
        "<b>Reactive Forms</b> con <code>NonNullableFormBuilder</code> y <code>Validators.required</code> / "
        "<code>maxLength(120)</code>. Si existe el parámetro <code>id</code>, activa la señal <code>modoEdicion</code>, "
        "consulta <code>GET /api/casos/:id</code> y rellena el formulario con <code>patchValue</code>. Al enviar, elige "
        "<code>actualizarCaso</code> (PUT) o <code>crearCaso</code> (POST) y, si la API responde con éxito, navega a "
        "<code>/rescates</code> con un parámetro de consulta (<code>creado</code> o <code>editado</code>) que la lista "
        "usa para mostrar el mensaje de confirmación. El botón se deshabilita mientras <code>enviando</code> es verdadero."
    ))
    add(code_block(
        "readonly form = this.fb.group({\n"
        "  titulo: ['', [Validators.required, Validators.maxLength(120)]],\n"
        "  categoria: ['', [Validators.required]],\n"
        "  ubicacion: ['', [Validators.required]],\n"
        "  nivel_urgencia: ['', [Validators.required]],\n"
        "  estado: ['pendiente'],\n"
        "  descripcion: ['', [Validators.required]],\n"
        "});\n\n"
        "enviar(): void {\n"
        "  if (this.form.invalid) { this.form.markAllAsTouched(); return; }\n"
        "  const datos = this.form.getRawValue();\n"
        "  const payload: CasoPayload = { ...datos, titulo: datos.titulo.trim(),\n"
        "    ubicacion: datos.ubicacion.trim(), descripcion: datos.descripcion.trim() };\n"
        "  const id = this.casoId();\n"
        "  const peticion$ = this.modoEdicion() && id\n"
        "    ? this.casosService.actualizarCaso(id, payload)\n"
        "    : this.casosService.crearCaso(payload);\n"
        "  peticion$.subscribe({\n"
        "    next: (respuesta) => {\n"
        "      this.enviando.set(false);\n"
        "      const queryParams = this.modoEdicion()\n"
        "        ? { editado: respuesta.data.titulo } : { creado: respuesta.data.titulo };\n"
        "      void this.router.navigate(['/rescates'], { queryParams });\n"
        "    },\n"
        "    error: (error: unknown) => {\n"
        "      this.errorServidor.set(extraerMensajeError(error));\n"
        "      this.enviando.set(false);\n"
        "    },\n"
        "  });\n"
        "}"
    ))

    add(h2("3.3 Lista (búsqueda, filtros, edición y eliminación)"))
    add(p(
        "La lista carga los casos con <code>GET /api/casos</code> y los guarda en una señal. La señal computada "
        "<code>filtrados</code> aplica en tiempo real la búsqueda por texto (título, descripción, ubicación, categoría y "
        "código) y los filtros de categoría, urgencia y estado. Cada fila muestra el código, la fecha formateada, el título, "
        "la categoría, las etiquetas de urgencia y estado, y los botones <b>Editar</b> (navega a <code>/editar/:id</code>) "
        "y <b>Eliminar</b>. La eliminación pide confirmación con <code>window.confirm</code>, llama a "
        "<code>DELETE /api/casos/:id</code> y actualiza la señal local con <code>update()</code>. La plantilla cubre los "
        "estados de carga, error, lista vacía y mensaje de éxito."
    ))
    add(code_block(
        "readonly filtrados = computed(() => {\n"
        "  const texto = this.busqueda().trim().toLowerCase();\n"
        "  const urgencia = this.filtroUrgencia();\n"
        "  const estado = this.filtroEstado();\n"
        "  const categoria = this.filtroCategoria();\n"
        "  return this.casos().filter((caso) => {\n"
        "    if (urgencia && caso.nivel_urgencia !== urgencia) return false;\n"
        "    if (estado && caso.estado !== estado) return false;\n"
        "    if (categoria && caso.categoria !== categoria) return false;\n"
        "    if (!texto) return true;\n"
        "    const contenido = [caso.titulo, caso.descripcion, caso.ubicacion,\n"
        "      CATEGORIA_LABEL[caso.categoria], codigoCaso(caso)].join(' ').toLowerCase();\n"
        "    return contenido.includes(texto);\n"
        "  });\n"
        "});"
    ))

    add(h2("3.4 Configuración de rutas y estructura del proyecto"))
    add(code_block(
        "export const routes: Routes = [\n"
        "  { path: '', pathMatch: 'full', redirectTo: 'dashboard' },\n"
        "  { path: 'dashboard', title: 'Inicio - Refugio Huellitas',\n"
        "    loadComponent: () =>\n"
        "      import('./pages/dashboard/dashboard.component').then((m) => m.DashboardComponent) },\n"
        "  { path: 'reportar', title: 'Reportar rescate - Refugio Huellitas',\n"
        "    loadComponent: () =>\n"
        "      import('./pages/formulario/formulario.component').then((m) => m.FormularioComponent) },\n"
        "  { path: 'editar/:id', title: 'Editar caso - Refugio Huellitas',\n"
        "    loadComponent: () =>\n"
        "      import('./pages/formulario/formulario.component').then((m) => m.FormularioComponent) },\n"
        "  { path: 'rescates', title: 'Rescates registrados - Refugio Huellitas',\n"
        "    loadComponent: () =>\n"
        "      import('./pages/lista/lista.component').then((m) => m.ListaComponent) },\n"
        "  { path: '**', redirectTo: 'dashboard' },\n"
        "];"
    ))
    add(Spacer(1, 4))
    add(code_block(
        "actividad_5/\n"
        "├── server.js · routes/ · controllers/ · models/ · config/ · middlewares/   # Backend Actividad 8\n"
        "└── sistema-rescue-frontend/\n"
        "    ├── vercel.json                      # Rewrite /api/* -> Render y fallback SPA\n"
        "    └── src/\n"
        "        ├── environments/                # environment.ts / environment.production.ts\n"
        "        └── app/\n"
        "            ├── app.ts · app.html · app.config.ts · app.routes.ts\n"
        "            ├── core/http-error.ts       # Traducción de errores HTTP\n"
        "            ├── models/caso.model.ts · caso-ui.ts\n"
        "            ├── services/casos.service.ts\n"
        "            └── pages/dashboard/ · formulario/ · lista/"
    ))


# ================================================================ 4. INTEGRACION
def build_section4():
    add(h1("4. Integración asíncrona con la API REST de la Actividad 8"))
    add(p(
        "Toda la comunicación con el backend se centraliza en <b>CasosService</b>, un servicio inyectable de Angular que "
        "encapsula las URL, los verbos HTTP y los tipos de respuesta. Los componentes nunca llaman a <code>fetch</code> "
        "directamente: dependen del servicio, lo que facilita el mantenimiento y las pruebas. El cliente HTTP se registró "
        "en <code>app.config.ts</code> con <code>provideHttpClient(withFetch())</code>."
    ))
    add(code_block(
        "import { HttpClient } from '@angular/common/http';\n"
        "import { Injectable, inject } from '@angular/core';\n"
        "import { Observable } from 'rxjs';\n"
        "import { environment } from '../../environments/environment';\n"
        "import { Caso, CasoPayload, RespuestaApi, SaludApi } from '../models/caso.model';\n\n"
        "@Injectable({ providedIn: 'root' })\n"
        "export class CasosService {\n"
        "  private readonly http = inject(HttpClient);\n"
        "  private readonly baseUrl = environment.apiUrl;\n\n"
        "  /** GET /api/salud */\n"
        "  obtenerSalud(): Observable<SaludApi> {\n"
        "    return this.http.get<SaludApi>(`${this.baseUrl}/salud`);\n"
        "  }\n\n"
        "  /** GET /api/casos */\n"
        "  obtenerCasos(): Observable<RespuestaApi<Caso[]>> {\n"
        "    return this.http.get<RespuestaApi<Caso[]>>(`${this.baseUrl}/casos`);\n"
        "  }\n\n"
        "  /** GET /api/casos/:id */\n"
        "  obtenerCaso(id: string): Observable<RespuestaApi<Caso>> {\n"
        "    return this.http.get<RespuestaApi<Caso>>(`${this.baseUrl}/casos/${encodeURIComponent(id)}`);\n"
        "  }\n\n"
        "  /** POST /api/casos */\n"
        "  crearCaso(payload: CasoPayload): Observable<RespuestaApi<Caso>> {\n"
        "    return this.http.post<RespuestaApi<Caso>>(`${this.baseUrl}/casos`, payload);\n"
        "  }\n\n"
        "  /** PUT /api/casos/:id */\n"
        "  actualizarCaso(id: string, payload: CasoPayload): Observable<RespuestaApi<Caso>> {\n"
        "    return this.http.put<RespuestaApi<Caso>>(`${this.baseUrl}/casos/${encodeURIComponent(id)}`, payload);\n"
        "  }\n\n"
        "  /** DELETE /api/casos/:id */\n"
        "  eliminarCaso(id: string): Observable<RespuestaApi<Record<string, never>>> {\n"
        "    return this.http.delete<RespuestaApi<Record<string, never>>>(\n"
        "      `${this.baseUrl}/casos/${encodeURIComponent(id)}`,\n"
        "    );\n"
        "  }\n"
        "}"
    , 6.85, 8.7))
    add(Spacer(1, 4))

    rows = [
        ["Método del servicio", "Verbo y endpoint", "Tipo de retorno", "Dónde se usa"],
        ["<code>obtenerSalud()</code>", "GET /api/salud", "Observable&lt;SaludApi&gt;", "Dashboard (estado de la API)"],
        ["<code>obtenerCasos()</code>", "GET /api/casos", "Observable&lt;RespuestaApi&lt;Caso[]&gt;&gt;", "Dashboard y Lista"],
        ["<code>obtenerCaso(id)</code>", "GET /api/casos/:id", "Observable&lt;RespuestaApi&lt;Caso&gt;&gt;", "Formulario en modo edición"],
        ["<code>crearCaso(payload)</code>", "POST /api/casos", "Observable&lt;RespuestaApi&lt;Caso&gt;&gt;", "Formulario en modo creación"],
        ["<code>actualizarCaso(id, payload)</code>", "PUT /api/casos/:id", "Observable&lt;RespuestaApi&lt;Caso&gt;&gt;", "Formulario en modo edición"],
        ["<code>eliminarCaso(id)</code>", "DELETE /api/casos/:id", "Observable&lt;RespuestaApi&lt;Record&lt;string, never&gt;&gt;&gt;", "Lista (botón Eliminar)"],
    ]
    add(table(rows, [124, 98, 141, CONTENT_W - 124 - 98 - 141], font_size=7.7, leading=9.6))

    add(h2("4.1 Asincronía, errores y experiencia de usuario"))
    add(p(
        "<b>Observables y operadores de RxJS.</b> Todos los métodos devuelven <code>Observable</code>; los componentes se "
        "suscriben y actualizan señales. El dashboard usa <code>forkJoin</code> para esperar dos respuestas en paralelo y "
        "<code>catchError</code> para degradar el chequeo de salud sin perder la lista de casos. No se usan llamadas "
        "bloqueantes ni recargas de página."
    ))
    add(p(
        "<b>Manejo de errores.</b> La función <code>extraerMensajeError</code> (<code>core/http-error.ts</code>) recibe "
        "cualquier error y devuelve un texto legible: si es <code>HttpErrorResponse</code> con estado 0 indica que no hay "
        "conexión con la API; si el backend envía el arreglo <code>errors</code> de <code>express-validator</code> une los "
        "mensajes; si envía <code>error</code> o <code>message</code> los muestra; y en cualquier otro caso informa el "
        "código HTTP. Así, los errores 400 de validación de la Actividad 8 se ven directamente en el formulario."
    ))
    add(p(
        "<b>Estados de la interfaz.</b> La lista y el dashboard muestran un indicador de carga mientras esperan la respuesta, "
        "un panel de error con botón de reintento si la petición falla, un estado vacío cuando no hay casos y mensajes de "
        "confirmación después de crear, editar o eliminar. El formulario desactiva el botón mientras envía para evitar "
        "peticiones duplicadas."
    ))
    add(p(
        "<b>Compatibilidad de identificadores.</b> El backend de la Actividad 8 devuelve <code>_id</code> cuando trabaja con "
        "MongoDB y <code>id</code> cuando usa el respaldo en memoria. Las funciones <code>idDeCaso()</code> y "
        "<code>codigoCaso()</code> (<code>models/caso.model.ts</code>) aceptan ambos formatos, por lo que la SPA funciona "
        "igual en local y en la nube."
    ))


# ================================================================ 5. DESPLIEGUE
def build_section5():
    add(h1("5. Despliegue en la nube"))
    add(p(
        "El sistema quedó publicado en tres servicios gratuitos independientes. La base de datos ya no es local: es un "
        "clúster de MongoDB Atlas accesible por internet, y el backend de Render se conecta a ella con la variable de "
        "entorno <code>MONGODB_URI</code>. Las credenciales no se incluyen en este documento ni en el repositorio."
    ))

    add(h2("5.1 MongoDB Atlas (base de datos)"))
    rows = [
        ["Elemento", "Configuración"],
        ["Clúster", "Jordania — plan gratuito M0 (proveedor cloud de Atlas)"],
        ["Base de datos", "<code>sistema-rescate</code>"],
        ["Colección", "<code>casos</code>"],
        ["Usuario de base de datos", "<code>ordan_admin</code> — rol Atlas admin"],
        ["Acceso a la red", "<code>0.0.0.0/0</code> (comentario «Render») para permitir la IP dinámica del plan gratuito"],
        ["Variable de conexión", "<code>MONGODB_URI = mongodb+srv://ordan_admin:********@jordan.qxauj5m.mongodb.net/sistema-rescate?retryWrites=true&amp;w=majority&amp;appName=Jordan</code> (contraseña oculta)"],
    ]
    add(table(rows, [124, CONTENT_W - 124], first_col_bold=True))

    add(h2("5.2 Render (backend API REST)"))
    rows = [
        ["Elemento", "Configuración"],
        ["Servicio", "<code>sistema-rescue-api</code> — tipo Web Service"],
        ["Región", "Oregón (US West)"],
        ["Repositorio y rama", "GitHub <code>jordansantillan/Actividad-1</code> · rama <code>feature/backend-api</code>"],
        ["Root Directory", "raíz del repositorio (donde está <code>server.js</code>)"],
        ["Build Command", "<code>npm install</code>"],
        ["Start Command", "<code>npm start</code>"],
        ["Instance Type", "Free — 0.1 CPU, 512 MB RAM (US$ 0 / mes)"],
        ["Variable de entorno", "<code>MONGODB_URI</code> con la cadena de Atlas (secreta); <code>PORT</code> lo asigna Render"],
        ["URL pública", link("https://sistema-rescue-api.onrender.com")],
    ]
    add(table(rows, [110, CONTENT_W - 110], first_col_bold=True))
    add(Spacer(1, 4))
    add(callout(
        "<b>Evidencia de los logs de Render:</b><br/>"
        "<font name='Consolas' size='8'>Conectado a MongoDB: mongodb+srv://ordan_admin:...@jordan.qxauj5m.mongodb.net/sistema-rescate...</font><br/>"
        "<font name='Consolas' size='8'>Servidor backend corriendo en http://localhost:10000</font><br/>"
        "<font name='Consolas' size='8'>Base de datos: MongoDB</font>"
    ))
    add(Spacer(1, 4))
    add(p(
        "<b>Nota sobre el plan gratuito:</b> Render suspende temporalmente la instancia tras un periodo de inactividad. "
        "La primera petición puede tardar hasta ~50 segundos en despertar el servicio; las siguientes son inmediatas. "
        "Esto es normal en el plan Free y no afecta a la persistencia de los datos, que viven en Atlas."
    ))

    add(h2("5.3 Vercel (frontend SPA)"))
    rows = [
        ["Elemento", "Configuración"],
        ["Proyecto", "<code>sistema-rescue-frontend</code> — plan Hobby"],
        ["Repositorio y rama", "GitHub <code>jordansantillan/Actividad-1</code> · rama <code>main</code> (commit <code>d084717</code>)"],
        ["Root Directory", "<code>sistema-rescue-frontend</code>"],
        ["Framework", "Angular"],
        ["Build Command", "<code>npm run build</code>"],
        ["Output Directory", "<code>dist/sistema-rescue-frontend/browser</code>"],
        ["Variables de entorno", "Ninguna: la API se consume mediante la ruta relativa <code>/api</code> del rewrite"],
        ["URL pública", link(URL_WEB)],
    ]
    add(table(rows, [110, CONTENT_W - 110], first_col_bold=True))
    add(Spacer(1, 4))
    add(p(
        "El archivo <code>vercel.json</code> cumple dos funciones: reenvía todo <code>/api/*</code> al backend público de "
        "Render y, mediante una expresión regular, devuelve <code>/index.html</code> para cualquier ruta que no sea un "
        "archivo, de modo que rutas como <code>/rescates</code> o <code>/editar/abc</code> funcionen al recargar el "
        "navegador (fallback SPA)."
    ))
    add(code_block(
        "{\n"
        "  \"$schema\": \"https://openapi.vercel.sh/vercel.json\",\n"
        "  \"buildCommand\": \"npm run build\",\n"
        "  \"outputDirectory\": \"dist/sistema-rescue-frontend/browser\",\n"
        "  \"rewrites\": [\n"
        "    {\n"
        "      \"source\": \"/api/:path*\",\n"
        "      \"destination\": \"https://sistema-rescue-api.onrender.com/api/:path*\"\n"
        "    },\n"
        "    {\n"
        "      \"source\": \"/((?!.*\\\\.).*)\",\n"
        "      \"destination\": \"/index.html\"\n"
        "    }\n"
        "  ]\n"
        "}"
    ))

    add(h2("5.4 Verificación de las URLs públicas"))
    add(p(
        "Las siguientes comprobaciones se realizaron con peticiones HTTP reales a las URLs de producción el "
        "<b>28 de diciembre de 2026</b>, además de la navegación con un navegador real (capturas de la sección 6)."
    ))
    ok = Paragraph("OK · 200", S["CellStatusOk"])
    rows = [
        ["#", "Prueba realizada", "URL", "Resultado"],
        ["1", "Salud de la API directa en Render", "https://sistema-rescue-api.onrender.com/api/salud",
         "HTTP 200 · <code>\"baseDatos\":\"MongoDB\"</code>"],
        ["2", "Listado directo en Render", "https://sistema-rescue-api.onrender.com/api/casos",
         "HTTP 200 · <code>\"fuente\":\"mongodb\"</code>, <code>\"count\":3</code>"],
        ["3", "Página principal de la SPA", "https://sistema-rescue-frontend.vercel.app/",
         "HTTP 200 · HTML con título «Refugio Huellitas - SPA Angular»"],
        ["4", "Ruta protegida por fallback SPA", "https://sistema-rescue-frontend.vercel.app/rescates",
         "HTTP 200 · devuelve la SPA y Angular resuelve la ruta"],
        ["5", "Proxy de Vercel hacia la API (salud)", "https://sistema-rescue-frontend.vercel.app/api/salud",
         "HTTP 200 · <code>\"baseDatos\":\"MongoDB\"</code>"],
        ["6", "Proxy de Vercel hacia la API (casos)", "https://sistema-rescue-frontend.vercel.app/api/casos",
         "HTTP 200 · <code>\"fuente\":\"mongodb\"</code>, <code>\"count\":3</code>"],
    ]
    rows_ok = []
    for i, r in enumerate(rows):
        if i == 0:
            rows_ok.append(r)
        else:
            rows_ok.append(r + [ok])
    add(table(rows_ok, [15, 118, 200, CONTENT_W - 15 - 118 - 200], font_size=7.7, leading=9.6,
              align_center_cols=(0,)))
    add(Spacer(1, 4))
    add(callout(
        "<b>Respuesta real de <code>GET /api/salud</code>:</b><br/>"
        "<font name='Consolas' size='7.6'>{\"success\":true,\"message\":\"API del Sistema de Control de Rescate funcionando correctamente\","
        "\"timestamp\":\"2026-12-28T04:10:01.296Z\",\"baseDatos\":\"MongoDB\"}</font><br/><br/>"
        "<b>Respuesta real de <code>GET /api/casos</code> (resumida):</b><br/>"
        "<font name='Consolas' size='7.6'>{\"success\":true,\"fuente\":\"mongodb\",\"count\":3,\"data\":[{\"titulo\":\"Ave con ala fracturada\","
        "\"categoria\":\"fauna-silvestre\",\"nivel_urgencia\":\"alta\",\"estado\":\"pendiente\"}, ...]}</font>"
    ))


# ================================================================ 6. EVIDENCIAS
def build_section6():
    add(h1("6. Evidencias de funcionamiento y pruebas"))
    add(p(
        "Se realizaron dos tipos de pruebas. Primero, una <b>prueba funcional local</b> en el navegador contra la API de la "
        "Actividad 8 en <code>http://localhost:3000</code> y la SPA en <code>http://localhost:4200</code>: se registró un "
        "caso nuevo (POST), se editó cambiando estado y urgencia (PUT), se eliminó con confirmación (DELETE) y se "
        "verificaron los mensajes de éxito, sin errores en la consola del navegador. Segundo, una <b>verificación en "
        "producción</b> de la SPA publicada en Vercel consumiendo los 3 casos reales almacenados en MongoDB Atlas a través "
        "del backend de Render; las capturas siguientes se tomaron directamente de las URLs públicas."
    ))
    add(p(
        "Los tres casos de ejemplo que se observan en las capturas de producción son: «Perro herido en la Avenida "
        "Universitaria» (perros, alta, en atención), «Gata con crías en estado de abandono» (gatos, media, pendiente) y "
        "«Ave con ala fracturada» (fauna silvestre, alta, pendiente)."
    ))

    add(h2("6.1 Capturas de la ejecución local"))
    add(figure("09_dashboard_inicio.png",
               "Figura 1 — Dashboard en ejecución local: bienvenida y contadores en vivo desde la API."))
    add(figure("09_dashboard_estadisticas.png",
               "Figura 2 — Dashboard local: tarjetas de estadísticas calculadas con signals y computed a partir de los datos de la API."))
    add(figure("09_lista_rescates.png",
               "Figura 3 — Lista de rescates en local: búsqueda, filtros y acciones Editar / Eliminar."))
    add(figure("09_formulario_reportar.png",
               "Figura 4 — Formulario para registrar un rescate con validaciones (Reactive Forms)."))

    add(KeepTogether([
        h2("6.2 Capturas del sistema publicado en Vercel"),
        p(
            "Las siguientes capturas corresponden a <b>https://sistema-rescue-frontend.vercel.app</b> y muestran datos reales "
            "provenientes de MongoDB Atlas a través del backend de Render. La Figura 5 muestra la portada del dashboard con "
            "«3 casos registrados», «1 en atención» y «2 urgentes activos»."
        ),
        *figure_parts("09_publico_dashboard.png",
                      "Figura 5 — Dashboard público en Vercel: indicadores calculados con datos reales de Atlas."),
    ]))
    add(figure("09_publico_estadisticas.png",
               "Figura 6 — Dashboard público: tarjetas de resumen y estado de la API (API en línea · Base de datos: MongoDB)."))
    add(figure("09_publico_salud.png",
               "Figura 7 — Estado de la API REST en producción: etiquetas «API en línea» y «Base de datos: MongoDB», y endpoints consumidos."))
    add(figure("09_publico_rescates.png",
               "Figura 8 — Lista pública: los 3 casos almacenados en MongoDB Atlas se muestran a través del proxy de Vercel hacia Render."))
    add(figure("09_publico_reportar.png",
               "Figura 9 — Formulario público de registro de un nuevo rescate en Vercel."))

    add(h2("6.3 Tabla resumen de pruebas"))
    rows = [
        ["Prueba", "Entorno", "Resultado"],
        ["Registrar caso (POST /api/casos)", "Local y público", "Caso creado, redirección a la lista y mensaje de éxito."],
        ["Editar caso (PUT /api/casos/:id)", "Local", "Estado cambiado a «resuelto» y urgencia a «baja»; datos actualizados."],
        ["Eliminar caso (DELETE /api/casos/:id)", "Local", "Confirmación, eliminación y mensaje de éxito."],
        ["Búsqueda y filtros combinados", "Local y público", "La señal computada <code>filtrados</code> actualiza la tabla en tiempo real."],
        ["Estados de carga, error y lista vacía", "Local", "Indicadores visibles y mensajes legibles sin romper la aplicación."],
        ["Carga de la SPA y rutas directas", "Público (Vercel)", "HTTP 200 en <code>/</code>, <code>/dashboard</code> y <code>/rescates</code>."],
        ["Persistencia en la nube", "Público (Render + Atlas)", "<code>\"fuente\":\"mongodb\"</code> y 3 documentos recuperados."],
    ]
    add(table(rows, [148, 108, CONTENT_W - 148 - 108], font_size=8.0, leading=10.0))


# ================================================================ 7. VIDEO
def build_section7():
    add(h1("7. Video de sustentación"))
    add(callout(
        "<b>Estado del video: PENDIENTE DE PUBLICACIÓN.</b><br/>"
        "Enlace del video: <b>[PEGAR AQUÍ EL ENLACE PÚBLICO O NO LISTADO DEL VIDEO]</b><br/>"
        "El video es <b>obligatorio</b>: su ausencia anula la calificación de la Actividad #9. Debe durar entre 5 y 10 "
        "minutos, ser público (o «no listado», nunca privado), mostrar el rostro del estudiante, explicar el código y la "
        "arquitectura, y demostrar el sistema funcionando en la URL pública.",
        bg=AMBER_BG, line=HexColor("#D97706"), text_color=HexColor("#78350F"), size=9.0, leading=12.6,
    ))
    add(Spacer(1, 5))

    add(h2("7.1 Requisitos que debe cumplir el video"))
    rows = [
        ["Requisito", "Cómo cumplirlo"],
        ["Duración de 5 a 10 minutos", "Grabar entre 8 y 9 minutos para tener margen; ensayar con cronómetro."],
        ["Rostro visible", "Cámara encendida al inicio (presentación) y al cierre; se puede usar cámara en pantalla durante toda la explicación."],
        ["Explicación del código", "Mostrar en el editor <code>app.routes.ts</code>, <code>casos.service.ts</code>, el dashboard, el formulario y la lista, señalando las partes clave."],
        ["Explicación de la arquitectura", "Mostrar el diagrama de la sección 2: navegador → Vercel → Render → MongoDB Atlas y explicar el proxy <code>/api</code>."],
        ["Demostración en vivo", "Abrir la URL pública y mostrar dashboard, filtros, registro de un caso, edición y eliminación; si se puede, ver el documento en Atlas."],
        ["Video público", "Subirlo a YouTube con visibilidad «Público» o «No listado»; nunca «Privado». Copiar el enlace y añadirlo a este PDF."],
        ["Audio y pantalla legibles", "Grabar en 720p o 1080p, horizontal, con micrófono claro y sin notificaciones que interrumpan."],
    ]
    add(table(rows, [118, CONTENT_W - 118], first_col_bold=True))

    add(h2("7.2 Guion sugerido (8 a 9 minutos)"))
    rows = [
        ["Tiempo", "Contenido", "Qué mostrar en pantalla"],
        ["0:00 – 0:30", "Presentación: nombre, asignatura, Actividad #9 y objetivo del proyecto.", "Cámara encendida; portada de este PDF."],
        ["0:30 – 1:30", "Arquitectura de tres capas y despliegue en la nube (Vercel, Render, Atlas).", "Diagrama de la sección 2 y URLs públicas."],
        ["1:30 – 3:00", "Código del frontend: rutas con lazy loading, servicio con HttpClient y Observables, signals y Reactive Forms.", "Editor de código: <code>app.routes.ts</code>, <code>casos.service.ts</code>, un componente."],
        ["3:00 – 4:00", "Integración con la Actividad 8: endpoints CRUD, <code>environment</code>, proxy de <code>vercel.json</code> y variable <code>MONGODB_URI</code> (sin mostrar la contraseña).", "<code>vercel.json</code>, <code>environment.production.ts</code> y logs de Render con «Base de datos: MongoDB»."],
        ["4:00 – 6:00", "Demostración: dashboard con estadísticas en vivo, estado de la API y lista con búsqueda y filtros.", "URL pública: <code>/dashboard</code> y <code>/rescates</code>."],
        ["6:00 – 8:00", "Demostración CRUD: registrar un caso, editarlo y eliminarlo; mostrar el mensaje de éxito y el cambio en las cifras.", "Formulario público, lista y, si es posible, la colección en Atlas."],
        ["8:00 – 9:00", "Cierre: conclusiones, limitaciones (despertar de Render) y enlaces del repositorio y del sistema.", "Cámara encendida; URL del repositorio y de Vercel."],
    ]
    add(table(rows, [66, 214, CONTENT_W - 66 - 214], font_size=7.8, leading=9.8))

    add(h2("7.3 Lista de verificación antes de subir el video"))
    checks = [
        "La duración está entre 5 y 10 minutos.",
        "Se ve el rostro del estudiante al menos al inicio y al cierre.",
        "Se explica el código de la SPA (servicio, rutas y componentes).",
        "Se explica la arquitectura y el despliegue en la nube.",
        "Se muestra el sistema funcionando en la URL pública, no en localhost.",
        "Se demuestra al menos crear, editar y eliminar un caso.",
        "El video se subió como «Público» o «No listado» (no privado).",
        "El enlace se pegó en la portada, en la sección 1.1 y en este apartado del PDF.",
    ]
    for c in checks:
        add(Paragraph("[&nbsp;&nbsp;]&nbsp;&nbsp;" + c, ParagraphStyle(
            "check", fontName="Calibri", fontSize=9.2, leading=13.4, textColor=TEXT,
            leftIndent=6, spaceAfter=1)))
    add(Spacer(1, 4))
    add(p(
        "<b>Al publicar el video:</b> pegar el enlace en los tres lugares indicados (portada, sección 1.1 y sección 7) y "
        "regenerar o editar este documento antes de subirlo a la plataforma. El enlace debe ser accesible sin solicitar "
        "permiso."
    ))


# ================================================================ 8. CONCLUSIONES
def build_section8():
    add(h1("8. Conclusiones"))
    add(p(
        "Se construyó una aplicación web completa y funcional: una SPA Angular modularizada en Dashboard, Formulario y "
        "Lista que consume la API REST de la Actividad 8 mediante peticiones HTTP asíncronas. La separación en un servicio "
        "dedicado (<code>CasosService</code>), el uso de Observables y <code>forkJoin</code>, los signals y computed para "
        "el estado derivado, y los Reactive Forms para la captura y validación de datos permitieron una interfaz reactiva, "
        "con estados de carga, error y confirmación claros."
    ))
    add(p(
        "El despliegue en la nube demostró que el sistema no depende de <code>localhost</code>: el frontend se sirve desde "
        "Vercel, el backend Express desde Render y la base de datos persiste en MongoDB Atlas. La regla de reescritura de "
        "<code>vercel.json</code> resolvió de forma sencilla la comunicación entre frontend y backend, y las pruebas "
        "públicas confirmaron respuestas HTTP 200 con <code>\"baseDatos\":\"MongoDB\"</code> y tres casos recuperados "
        "desde Atlas."
    ))
    add(p(
        "Quedó documentada una limitación propia del plan gratuito de Render: la instancia se suspende por inactividad y "
        "la primera petición puede demorar hasta 50 segundos. Para el alcance académico es aceptable; en un entorno real "
        "se contrataría un plan de pago o un servicio con instancia siempre activa. Finalmente, el video de sustentación "
        "queda pendiente de publicación y su enlace se incorporará a este documento para completar la entrega."
    ))

    add(h2("Referencias rápidas"))
    refs = [
        ("Sistema público (Vercel)", URL_WEB),
        ("API pública (Render)", URL_API),
        ("Repositorio Frontend", URL_FRONT_REPO),
        ("Repositorio Backend", URL_BACK_REPO),
    ]
    for name, url in refs:
        add(Paragraph(
            "<b>%s:</b> %s" % (name, link(url)),
            ParagraphStyle("Ref", fontName="Calibri", fontSize=8.8, leading=11.6, textColor=TEXT, spaceAfter=2),
        ))


# ================================================================ DOCUMENTO
def main():
    doc = BaseDocTemplate(
        OUT,
        pagesize=A4,
        leftMargin=MARGIN_L,
        rightMargin=MARGIN_R,
        topMargin=MARGIN_T,
        bottomMargin=MARGIN_B,
        title="Actividad #9 - Proyecto Final SPA Angular - Jordan Santillan",
        author="Jordan Santillán",
        subject="Sistema de Control de Rescate - Actividad 9",
    )
    frame_cover = Frame(MARGIN_L, 34, CONTENT_W, PAGE_H - 34 - 26, id="cover",
                        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    frame_body = Frame(MARGIN_L, MARGIN_B, CONTENT_W, PAGE_H - MARGIN_T - MARGIN_B, id="body",
                       leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([
        PageTemplate(id="Cover", frames=[frame_cover], onPage=draw_cover_decor),
        PageTemplate(id="Body", frames=[frame_body], onPage=draw_header_footer),
    ])

    build_cover()
    build_section1()
    build_section2()
    build_section3()
    build_section4()
    build_section5()
    build_section6()
    build_section7()
    build_section8()

    doc.build(_flow, canvasmaker=NumberedCanvas)
    print("PDF generado:", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
