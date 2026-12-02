# Portafolio de Conversión Hospitalaria

**Área temporal exterior de Urgencias ante un incidente con víctimas múltiples · Hospital General Dr. Manuel Gea González**

BI2006B · Gestión y validación de tecnologías biomédicas · Etapa 3 · Gpo. 602 · Tecnológico de Monterrey

| Integrante | Matrícula |
|---|---|
| Montserrat Hernández de la Concha | A01723722 |
| Valentina Herrera Pacheco | A01753621 |
| Blanca Kossethe Moreno Real | A01254056 |
| María Alejandra León Suárez | A00842738 |

## Contenido

| Cap. | Página | Paso |
|---|---|---|
| 00 | `index.html` — Portada, resumen ejecutivo y organización | 3.7 |
| 01 | `01-diagnostico.html` — Diagnóstico y problema validado | Etapa 1 |
| 02 | `02-plan-tecnologico.html` — Plan tecnológico | Etapa 2 |
| 03 | `03-evolucion.html` — Qué cambió del plan a la estrategia final | Etapa 2 → 3 |
| 04 | `04-evaluacion-tecnologia.html` — Evaluación y selección de tecnología | 3.1 |
| 05 | `05-infraestructura.html` — Infraestructura y documentación | 3.2 |
| 06 | `06-entrevista.html` — Entrevista de validación | 3.3 |
| 07 | `07-cumplimiento.html` — Verificación de cumplimiento regulatorio | 3.4 |
| 08 | `08-diagrama-conversion.html` — Diagrama de flujo de conversión | 3.5 |
| 09 | `09-documentacion.html` — Guías y listas imprimibles | 3.6 |
| 10 | `10-bitacora-ia.html` — Bitácora de uso de IA | 3.8 |
| 11 | `11-referencias.html` — Referencias APA 7 | — |
| 12 | `12-anexos.html` — Entregables originales del semestre | — |

`imprimir.html` reúne todos los capítulos en una sola página para exportar a PDF.

## Publicar con GitHub Pages

1. Sube el contenido de esta carpeta a la raíz de un repositorio (rama `main`).
2. En el repositorio: **Settings → Pages → Build and deployment → Source: Deploy from a branch**, rama `main`, carpeta `/ (root)` → **Save**.
3. En 1–2 minutos el sitio queda en `https://<usuario>.github.io/<repositorio>/`.

## Editar

El contenido vive en `src/*.html`; los datos generales (número de equipo, fecha, integrantes) están al inicio de `build.py`. Después de editar:

```bash
python3 build.py
```

Esto regenera todas las páginas y `imprimir.html`. No requiere dependencias.
