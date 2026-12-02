#!/usr/bin/env python3
"""Genera el sitio estático del Portafolio de Conversión Hospitalaria.

Uso:  python3 build.py
Edita el contenido en src/*.html y los datos generales aquí abajo.
Produce index.html + un .html por capítulo + imprimir.html (versión única para PDF).
"""
from pathlib import Path

ROOT = Path(__file__).parent

# ---- Datos generales (editar aquí) -------------------------------------------
EQUIPO = "Equipo X"          # <- cambiar por el número real, p. ej. "Equipo 4"
GRUPO = "Gpo. 602"
MATERIA = "BI2006B · Gestión y validación de tecnologías biomédicas"
PROFESORA = "Profa. Anabel Saldierna Castro"
FECHA = "1 de diciembre de 2026"
INTEGRANTES = [
    ("Montserrat Hernández de la Concha", "A01723722"),
    ("Valentina Herrera Pacheco", "A01753621"),
    ("Blanca Kossethe Moreno Real", "A01254056"),
    ("María Alejandra León Suárez", "A00842738"),
]
TITULO = "Portafolio de Conversión Hospitalaria"
SUBTITULO = "Área temporal exterior de Urgencias ante un incidente con víctimas múltiples · Hospital General Dr. Manuel Gea González"

# (slug, número, grupo, título corto nav, paso, título página, entrada)
PAGES = [
    ("index", "00", "Inicio", "Portada y guía de uso", "3.7",
     None, None),
    ("01-diagnostico", "01", "Antecedentes · Etapas 1 y 2", "Diagnóstico y problema", "Etapa 1",
     "Diagnóstico y problema validado",
     "De dónde parte la estrategia: la contingencia, el área, el estado actual del Servicio de Urgencias del Hospital Gea González y el problema validado con una profesional."),
    ("02-plan-tecnologico", "02", "Antecedentes · Etapas 1 y 2", "Plan tecnológico", "Etapa 2",
     "Plan tecnológico",
     "Cómo la brecha de la Etapa 1 se tradujo en categorías de tecnología, requisitos regulatorios preliminares, croquis del área y mapa de documentación."),
    ("03-evolucion", "03", "Antecedentes · Etapas 1 y 2", "Del plan a la estrategia final", "Etapa 2 → 3",
     "Del plan a la estrategia final: qué cambió y por qué",
     "Trazabilidad de cada decisión que se corrigió entre el plan de la Etapa 2 y la estrategia final, para que no queden contradicciones entre etapas."),
    ("04-evaluacion-tecnologia", "04", "Estrategia final · Etapa 3", "Evaluación de tecnología", "Paso 3.1",
     "Evaluación y selección final de tecnología",
     "Tres marcas o modelos comparados para cada una de las cuatro tecnologías, con criterios exclusivamente técnicos, y la selección final en orden de prioridad."),
    ("05-infraestructura", "05", "Estrategia final · Etapa 3", "Infraestructura y documentación", "Paso 3.2",
     "Necesidades de infraestructura y documentación",
     "Lo que el sitio debe tener para que las tecnologías seleccionadas operen con seguridad: energía, oxígeno, agua, ambiente, distribución, y qué documento necesita cada audiencia."),
    ("06-entrevista", "06", "Estrategia final · Etapa 3", "Entrevista de validación", "Paso 3.3",
     "Entrevista de validación",
     "Lo que dijo un gerente de Ingeniería Biomédica con experiencia en contingencias de alta ocupación y cómo cambió la estrategia a partir de ello."),
    ("07-cumplimiento", "07", "Estrategia final · Etapa 3", "Cumplimiento regulatorio", "Paso 3.4",
     "Verificación de cumplimiento regulatorio",
     "Regulación por regulación: quién la emite, qué numeral aplica a cada tecnología, cómo lo cumple la estrategia y qué conflictos entre normas se resolvieron."),
    ("08-diagrama-conversion", "08", "Estrategia final · Etapa 3", "Diagrama de flujo de conversión", "Paso 3.5",
     "Diagrama de flujo de conversión",
     "El proceso completo, de la preparación previa al regreso a «listo»: cinco fases, un carril paralelo, compuertas de seguridad y la explicación de cada paso."),
    ("09-documentacion", "09", "Estrategia final · Etapa 3", "Documentación de conversión", "Paso 3.6",
     "Documentación de conversión",
     "Guías rápidas y listas de verificación listas para imprimir, una por tecnología seleccionada, más la liberación preapertura y la bitácora de turno."),
    ("10-bitacora-ia", "10", "Soporte", "Bitácora de uso de IA", "Paso 3.8",
     "Bitácora de uso de IA",
     "Registro acumulado desde la Etapa 1: qué se pidió, qué se conservó, cambió o rechazó, y cómo se verificó cada fuente."),
    ("11-referencias", "11", "Soporte", "Referencias (APA 7)", "APA",
     "Referencias",
     "Fuentes reales consultadas en las tres etapas, en formato APA 7.ª edición."),
    ("12-anexos", "12", "Soporte", "Anexos y evidencias", "Anexos",
     "Anexos y evidencias del curso",
     "Entregables originales de las etapas y actividades de módulo que sustentan este portafolio, disponibles para descarga."),
]

# ---- Plantillas ---------------------------------------------------------------

def nav_html(active):
    out, group = [], None
    for slug, num, grp, short, step, *_ in PAGES:
        if grp != group:
            out.append(f'<li class="group">{grp}</li>')
            group = grp
        cls = ' class="active" aria-current="page"' if slug == active else ""
        out.append(f'<li><a href="{slug}.html"{cls}><span class="n">{num}</span>'
                   f'<span>{short}<span class="step">{step}</span></span></a></li>')
    return "\n".join(out)


def head(title):
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{TITULO}: {SUBTITULO}. {MATERIA}.">
<link rel="stylesheet" href="assets/css/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%230b4f6c'/%3E%3Cpath d='M13 7h6v6h6v6h-6v6h-6v-6H7v-6h6z' fill='white'/%3E%3C/svg%3E">
</head>
"""


def page_header(num, step, title, lede):
    return f"""<header class="page-head">
  <div class="meta"><span class="chap">Capítulo {num}</span><span>{step}</span><span>{EQUIPO} · {GRUPO}</span></div>
  <h1>{title}</h1>
  <p class="lede">{lede}</p>
</header>"""


def team_html():
    return "".join(f"<div><b>{n}</b><span>{m}</span></div>" for n, m in INTEGRANTES)


def fill(text):
    return (text.replace("{{EQUIPO}}", EQUIPO).replace("{{GRUPO}}", GRUPO)
                .replace("{{MATERIA}}", MATERIA).replace("{{PROFESORA}}", PROFESORA)
                .replace("{{FECHA}}", FECHA).replace("{{TEAM}}", team_html())
                .replace("{{TITULO}}", TITULO).replace("{{SUBTITULO}}", SUBTITULO))


def build_page(i):
    slug, num, grp, short, step, title, lede = PAGES[i]
    body = fill((ROOT / "src" / f"{slug}.html").read_text(encoding="utf-8"))
    header = "" if title is None else page_header(num, step, title, lede)
    prev_ = PAGES[i - 1] if i > 0 else None
    next_ = PAGES[i + 1] if i < len(PAGES) - 1 else None
    pager = '<nav class="pager" aria-label="Capítulos">'
    if prev_:
        pager += f'<a class="prev" href="{prev_[0]}.html"><div class="lbl">← Anterior · {prev_[1]}</div>{prev_[3]}</a>'
    if next_:
        pager += f'<a class="next" href="{next_[0]}.html"><div class="lbl">Siguiente · {next_[1]} →</div>{next_[3]}</a>'
    pager += "</nav>"
    page_title = f"{TITULO} · {EQUIPO}" if title is None else f"{num} · {title} — {TITULO}"
    html = head(page_title) + f"""<body>
<div class="layout">
  <aside class="sidebar" id="sidebar">
    <a class="brand" href="index.html">
      <div class="kicker">{EQUIPO} · {GRUPO}</div>
      <div class="title">{TITULO}</div>
      <div class="sub">Urgencias · Hospital Gea González · Incidente con víctimas múltiples</div>
    </a>
    <ul class="nav">{nav_html(slug)}</ul>
    <div class="side-foot">
      <a href="imprimir.html">Versión completa para imprimir / PDF</a><br>
      {MATERIA}
    </div>
  </aside>
  <div class="main">
    <div class="topbar"><button type="button" id="navbtn" aria-controls="sidebar" aria-expanded="false">☰ Índice</button><span class="t">{TITULO}</span></div>
    <main class="content">
{header}
{body}
{pager}
    </main>
  </div>
</div>
<script src="assets/js/main.js"></script>
</body>
</html>
"""
    (ROOT / f"{slug}.html").write_text(html, encoding="utf-8")


def build_print():
    parts = []
    for slug, num, grp, short, step, title, lede in PAGES:
        body = fill((ROOT / "src" / f"{slug}.html").read_text(encoding="utf-8"))
        header = "" if title is None else page_header(num, step, title, lede)
        parts.append(f'<section class="chapter" id="{slug}">\n{header}\n{body}\n</section>')
    toc = "".join(f"<tr><td class='mono'>{p[1]}</td><td>{p[5] or 'Portada, organización y guía de uso'}</td><td>{p[4]}</td></tr>"
                  for p in PAGES)
    toc_html = f"""<section class="chapter"><header class="page-head"><div class="meta"><span class="chap">Índice</span></div><h1>Contenido del portafolio</h1>
<p class="lede">Versión imprimible del sitio web. Cada capítulo corresponde a una página del sitio y a un paso de la guía de la Etapa 3.</p></header>
<div class="table-wrap"><table><thead><tr><th>Cap.</th><th>Contenido</th><th>Paso</th></tr></thead><tbody>{toc}</tbody></table></div></section>"""
    parts.insert(1, toc_html)
    html = head(f"{TITULO} · {EQUIPO} · versión imprimible") + f"""<body class="printable">
<main class="content">
{''.join(parts)}
</main>
</body></html>"""
    (ROOT / "imprimir.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    for i in range(len(PAGES)):
        build_page(i)
    build_print()
    print(f"OK: {len(PAGES)} páginas + imprimir.html")
