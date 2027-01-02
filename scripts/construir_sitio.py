"""Regenera todas las páginas del sitio desde los documentos .md.

Uso:  python3 scripts/construir_sitio.py

1. Genera las plantillas de Colab y la página de ejercicios.
2. Convierte cada documento de la guía a su página HTML.
3. Convierte el documento.md de cada entrega de ejercicios a
   ejemplos/entrega_<usuaria>.html.

La automatización de GitHub lo ejecuta cada vez que algo entra a main, así que
nadie necesita ejecutar Python para publicar.
"""
import os
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = [
    ("00_mision_comun.md", "mision_comun.html", "mision_comun_animacion.html"),
    ("ejemplo_1_bates_acero304.md", "ejemplo_1.html", "ejemplo_1_animacion.html"),
    ("ejemplo_2_bates_al6061.md", "ejemplo_2.html", "ejemplo_1_animacion.html"),
    ("ejemplo_3_finocyl_acero304.md", "ejemplo_3.html", None),
    ("04_modelo_camara.md", "modelo_camara.html", None),
    ("05_carcasa.md", "carcasa.html", None),
    ("06_tobera.md", "tobera.html", None),
    ("ejercicios.md", "ejercicios.html", None),
]


def correr(*args):
    print("→", " ".join(args))
    subprocess.run([sys.executable, *args], cwd=RAIZ, check=True)


correr("ejercicios/plantillas/generar_plantillas.py")
for md, html, frag in DOCS:
    correr("scripts/md_a_html.py", "ejemplos/" + md, "ejemplos/" + html, *(["ejemplos/" + frag] if frag else []))
entregas = os.path.join(RAIZ, "ejercicios", "entregas")
for u in sorted(os.listdir(entregas)):
    doc = os.path.join(entregas, u, "documento.md")
    if os.path.isfile(doc):
        correr("scripts/md_a_html.py", os.path.relpath(doc, RAIZ), "ejemplos/entrega_%s.html" % u.strip("_"))
print("sitio listo")
