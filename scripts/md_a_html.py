"""Convierte un documento .md en formato de hoja dividida en una página HTML.

Uso:
    pip install markdown
    python3 scripts/md_a_html.py ejemplos/00_mision_comun.md ejemplos/mision_comun.html

La página resultante se ve igual que la versión publicada en el chat y se
puede abrir en el navegador o publicar con GitHub Pages. El estilo está en
scripts/hoja.css. Hay que volver a ejecutar este script cada vez que cambie
el .md, para que la página quede igual al documento.
"""
import re, sys, html, unicodedata

def slug(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")
import markdown, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

args = [a for a in sys.argv[1:] if not a.startswith("--")]
src, salida = args[0], args[1]
fragmento = open(args[2], encoding="utf-8").read() if len(args) > 2 else ""
sin_envoltura = "--sin-envoltura" in sys.argv
md = open(src, encoding="utf-8").read()
import os
estilo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "hoja.css"), encoding="utf-8").read()

# --- proteger matemáticas ---
math = []
def guardar(m):
    t = m.group(0).replace("<", r"\lt ").replace(">", r"\gt ")
    math.append(t)
    return f"@@M{len(math)-1}@@"
def proteger(t):
    t = re.sub(r"\$\$.+?\$\$", guardar, t, flags=re.S)
    t = re.sub(r"(?<!\$)\$(?!\$)[^$\n]+?\$", guardar, t)
    return t
def restaurar(t):
    return re.sub(r"@@M(\d+)@@", lambda m: html.escape(math[int(m.group(1))], quote=False), t)
PAGINAS = {   # documento .md -> página publicada
    "00_mision_comun.md": "mision_comun.html",
    "ejemplo_1_bates_acero304.md": "ejemplo_1.html",
    "ejemplo_2_bates_al6061.md": "ejemplo_2.html",
    "ejemplo_3_finocyl_acero304.md": "ejemplo_3.html",
    "04_modelo_camara.md": "modelo_camara.html",
    "05_carcasa.md": "carcasa.html",
    "06_tobera.md": "tobera.html",
    "ejercicios.md": "ejercicios.html",
}
REPO = "https://github.com/ATLASX-ROCKETRY/motor-solido/blob/main/"


def enlace(m):
    href = m.group(1)
    base, _, ancla = href.partition("#")
    if base in PAGINAS:
        return f'href="{PAGINAS[base]}{"#" + ancla if ancla else ""}"'
    if base.startswith("../") and base.endswith(".md"):
        return f'href="{REPO}{base[3:]}"'
    return m.group(0)


def md2h(t):
    h = restaurar(markdown.markdown(proteger(t.strip()), extensions=["tables", "sane_lists"]))
    return re.sub(r'href="([^"]+)"', enlace, h)

# --- separar secciones ---
COL_IZQ, COL_DER = "Resolución", "Suposición y análisis"
mc = re.search(r"^\*\*Columnas:\*\*\s*(.+?)\s*\|\s*(.+?)\s*$", md, flags=re.M)
if mc:
    COL_IZQ, COL_DER = mc.group(1), mc.group(2)
    md = md[:mc.start()] + md[mc.end():]
partes = re.split(r"^## ", md, flags=re.M)
cabecera, secciones = partes[0], partes[1:]

def envolver_tablas(h):
    return re.sub(r"(<table>.*?</table>)", r'<div class="tabla">\1</div>', h, flags=re.S)

def fila(res, nota):
    res_h = envolver_tablas(md2h(res))
    nota_txt = nota.strip()
    if nota_txt.startswith("*") and "no hay suposiciones" in nota_txt or "Fila de definiciones" in nota_txt:
        return f'<div class="fila"><div class="res">{res_h}</div><div class="nota sin"><p class="vacia">{md2h(nota_txt)[3:-4]}</p></div></div>'
    return f'<div class="fila"><div class="res">{res_h}</div><div class="nota">{envolver_tablas(md2h(nota_txt))}</div></div>'

def resultado(bloque):
    lineas = [l[1:].strip() for l in bloque.strip().splitlines() if l.startswith(">")]
    lineas = [l for l in lineas if l]
    res = next((l for l in lineas if l.startswith("**Resultado")), "")
    sig = next((l for l in lineas if "Con este resultado" in l), "")
    res = re.sub(r"^\*\*Resultado[^*]*:\*\*\s*", "", res)
    sig = re.sub(r"^\*\*Con este resultado →\*\*\s*", "", sig)
    return ('<div class="resultado"><div><b class="etq">Resultado</b>'
            f'<div class="valor">{md2h(res)}</div></div>'
            f'<div class="sig"><b class="etq">Con este resultado →</b>{md2h(sig)}</div></div>')

# --- aprendizaje: glosario, repaso y calculadoras (aprendizaje/<mismo nombre>.md) ---
import aprendizaje as apr
ruta_apr = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "aprendizaje", os.path.basename(src))
APR = apr.leer(ruta_apr) if os.path.exists(ruta_apr) else None
URL_APR = "https://github.com/ATLASX-ROCKETRY/motor-solido/edit/main/aprendizaje/" + os.path.basename(src)
con_repaso = set()

out = []
indice = []   # (id, etiqueta corta, título) para la barra de navegación
for sec in secciones:
    titulo, _, cuerpo = sec.partition("\n")
    titulo = titulo.strip()
    cuerpo = cuerpo.replace("\n---\n", "\n").strip()
    if cuerpo.endswith("---"):
        cuerpo = cuerpo[:-3]
    ident = slug(titulo.split("—")[0])

    if titulo.startswith("Cómo leer"):
        d_izq = "Qué se calcula, con qué ecuación, qué significa cada término y el resultado."
        d_der = "Cada simplificación o dato supuesto, por qué se acepta y cuánto cambia el resultado si no se cumple. Solo usa lo calculado hasta ese paso."
        if mc:
            bal = re.findall(r"^- \*\*.+?\*\*[^:]*:\s*(.+)$", cuerpo, flags=re.M)
            if len(bal) >= 2:
                d_izq, d_der = restaurar(bal[0]), restaurar(bal[1])
        out.append(f'<section class="leyenda" aria-label="Cómo leer"><div><b>{COL_IZQ}</b><span>{d_izq}</span></div>'
                   f'<div class="l-nota"><b>{COL_DER}</b><span>{d_der}</span></div></section>')
        seq = re.search(r"\*\*Secuencia:\*\*(.*)", cuerpo).group(1)
        chips = "".join(f'<a href="#{slug(c.split("(")[0])}">{html.escape(c.strip())}</a><i>→</i>' for c in seq.split("→"))
        out.append(f'<nav class="flujo" aria-label="Secuencia">{chips[:-8]}</nav>')
        continue
    if titulo.startswith("Animación"):
        out.append(fragmento if fragmento else f'<section class="resumen" id="{ident}"><h2>{html.escape(titulo)}</h2>{md2h(cuerpo)}</section>')
        continue
    if titulo.startswith(("Resumen", "Comparación", "Elige", "Cómo entregar", "Cómo se revisa")):
        indice.append((ident, titulo.split(":")[0].split("—")[0].strip(), ""))
        out.append(f'<section class="resumen" id="{ident}"><h2>{html.escape(titulo)}</h2>{envolver_tablas(md2h(cuerpo))}</section>')
        continue

    m = re.match(r"(.+?)\s*—\s*(.*)", titulo)
    if m:
        eyebrow, h2 = m.group(1), m.group(2)
    else:
        eyebrow, h2 = "Sección", titulo
    antes, _, resto = cuerpo.partition("<table>")
    tabla, _, despues = resto.partition("</table>")
    cab = []
    for p in [x.strip() for x in antes.strip().split("\n\n") if x.strip()]:
        if p.startswith("**Pregunta"):
            cab.append(f'<p class="pregunta">{md2h(p)[3:-4]}</p>')
        elif p.startswith("**Viene") or p.startswith("Cálculo"):
            cab.append(f'<p class="viene">{md2h(p)[3:-4]}</p>')
        else:
            cab.append(f'<div class="aclara">{md2h(p)}</div>')
    filas = []
    for tr in re.findall(r"<tr>(.*?)</tr>", tabla, flags=re.S):
        celdas = re.findall(r"<td[^>]*>(.*?)</td>", tr, flags=re.S)
        if len(celdas) == 2:
            filas.append(fila(*celdas))
    num = eyebrow.split()[-1] if m else "P"
    indice.append((ident, eyebrow, h2))
    cuerpo_h = "".join(filas)
    repaso = ""
    if APR:
        cuerpo_h = apr.marcar_glosario(cuerpo_h, APR["glosario"])
        repaso = apr.bloque_repaso(ident, APR["pasos"].get(eyebrow, []), md2h, URL_APR)
        if repaso:
            con_repaso.add(ident)
    out.append(f'<article class="paso" id="{ident}"><div class="paso-cab"><div class="eyebrow">{eyebrow}</div><h2>{html.escape(h2)}</h2>{"".join(cab)}</div>'
               f'<div class="colcab"><div>{COL_IZQ}</div><div>{COL_DER}</div></div>{cuerpo_h}{resultado(despues)}{repaso}</article>')

# --- cabecera del documento ---
cab_lineas = cabecera.strip().splitlines()
titulo_doc = cab_lineas[0].lstrip("# ").strip()
nombre_tab = titulo_doc.split("—")[0].strip() + " · Atlas X"
intro_md = "\n".join(l for l in cab_lineas[1:] if not l.startswith("Ecuaciones:") and not l.startswith("**Versión web"))

extra_css = "" if not mc else f'@media (max-width: 780px) {{ .nota::before {{ content: "{COL_DER}"; }} }}'

# --- navegación entre documentos (orden de lectura de la guía) ---
DOCS = [
    ("mision_comun.html", "Misión común", "Pasos 1 a 7"),
    ("ejemplo_1.html", "Ejemplo 1", "BATES · acero 304"),
    ("ejemplo_2.html", "Ejemplo 2", "BATES · aluminio 6061"),
    ("ejemplo_3.html", "Ejemplo 3", "Finocyl · acero 304"),
    ("modelo_camara.html", "Modelo de cámara", "Pasos 13 a 16"),
    ("carcasa.html", "Carcasa", "Pasos 17 a 21"),
    ("tobera.html", "Tobera", "Pasos 22 a 25"),
    ("ejercicios.html", "Ejercicios", "Diseña tu propio motor"),
]
actual = os.path.basename(salida)
pos = next((i for i, d in enumerate(DOCS) if d[0] == actual), None)

def li_doc(i, d):
    cur = ' aria-current="page"' if i == pos else ""
    return f'<li><a href="{d[0]}"{cur}><b>{html.escape(d[1])}</b><span>{html.escape(d[2])}</span></a></li>'

def li_paso(ident, etq, tit):
    t = f'<b>{html.escape(etq)}</b>' + (f'<span>{html.escape(restaurar(tit))}</span>' if tit else "")
    return f'<li><a href="#{ident}" data-paso="{ident}">{t}</a></li>'

LOGO = ('<svg viewBox="0 0 100 100" aria-hidden="true">'
        '<path class="logo-r" d="M5 85c2 7 15 8 31-1C54 74 70 56 83 35l-2.2-1.4C68 53 52 70 34 80 20 88 9 88 5 85z"/>'
        '<g class="logo-r" transform="translate(86 24) rotate(-52)"><path d="M-9 -3.2h11c4 0 8 1.6 10 3.2-2 1.6-6 3.2-10 3.2h-11z"/>'
        '<path d="M-9 -3.2l-4 -5h5l5 5z M-9 3.2l-4 5h5l5-5z"/></g>'
        '<path class="logo-n" d="M7 85C16 58 38 22 55 17c9-3 14 5 17 15l14 54H70L59 41c-2-8-4-11-8-9C38 39 20 66 12 86z"/></svg>')
nombre_doc = DOCS[pos][1] if pos is not None else titulo_doc.split("—")[0].strip()
barra = f"""<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="barra" role="banner">
  <div class="barra-in">
    <a class="marca" href="../index.html" title="Volver a la portada">{LOGO} Atlas <span class="x">X</span> <span class="marca-sub">· Motor KNSB</span></a>
    <details class="menu" id="menu-docs">
      <summary aria-label="Cambiar de documento"><span class="menu-etq">Documento</span> <span class="menu-val">{html.escape(nombre_doc)}</span></summary>
      <ol class="lista">{"".join(li_doc(i, d) for i, d in enumerate(DOCS))}</ol>
    </details>
    <details class="menu" id="menu-pasos">
      <summary aria-label="Ir a un paso"><span class="menu-etq">Estás en</span> <span class="menu-val" id="paso-actual">{html.escape(indice[0][1]) if indice else "Inicio"}</span></summary>
      <ol class="lista">{"".join(li_paso(*x) for x in indice)}</ol>
    </details>
    <button class="tema" id="tema" type="button" aria-label="Cambiar entre tema claro y oscuro" title="Tema claro / oscuro"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M21 14.5A8.5 8.5 0 0 1 9.5 3a.6.6 0 0 0-.8-.7A9.5 9.5 0 1 0 21.7 15.3a.6.6 0 0 0-.7-.8z"/></svg></button>
  </div>
  <div class="progreso" aria-hidden="true"><i id="progreso"></i></div>
</header>"""

def tarjeta_vecina(i, rol):
    if i is None or i < 0 or i >= len(DOCS):
        return '<span></span>'
    d = DOCS[i]
    return f'<a class="vecino {rol}" href="{d[0]}"><small>{"← Anterior" if rol == "ant" else "Siguiente →"}</small><b>{html.escape(d[1])}</b><span>{html.escape(d[2])}</span></a>'

pie = f"""<nav class="vecinos" aria-label="Documentos vecinos">{tarjeta_vecina(None if pos is None else pos - 1, "ant")}{tarjeta_vecina(None if pos is None else pos + 1, "sig")}</nav>
<footer class="pie"><a href="../index.html">Portada de la guía</a> · <a href="https://github.com/ATLASX-ROCKETRY/motor-solido">Repositorio</a> · <a href="#contenido">Volver arriba ↑</a></footer>"""

script_nav = """<script>
(function () {
  var raiz = document.documentElement, KEY = 'atlas-tema';
  try { var g = localStorage.getItem(KEY); if (g) raiz.dataset.theme = g; } catch (e) {}
  var bt = document.getElementById('tema');
  if (bt) bt.onclick = function () {
    var oscuro = raiz.dataset.theme ? raiz.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    raiz.dataset.theme = oscuro ? 'light' : 'dark';
    try { localStorage.setItem(KEY, raiz.dataset.theme); } catch (e) {}
  };
  var menus = document.querySelectorAll('.barra details');
  menus.forEach(function (m) { m.addEventListener('toggle', function () { if (m.open) menus.forEach(function (o) { if (o !== m) o.open = false; }); }); });
  document.addEventListener('click', function (e) { menus.forEach(function (m) { if (!m.contains(e.target) || e.target.closest('a')) m.open = false; }); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') menus.forEach(function (m) { m.open = false; }); });
  var enl = Array.prototype.slice.call(document.querySelectorAll('[data-paso]'));
  var secs = enl.map(function (a) { return document.getElementById(a.dataset.paso); });
  var val = document.getElementById('paso-actual'), bar = document.getElementById('progreso');
  function marcar() {
    var y = window.scrollY + 120, k = 0;
    secs.forEach(function (s, i) { if (s && s.offsetTop <= y) k = i; });
    enl.forEach(function (a, i) { a.classList.toggle('activo', i === k); });
    if (val && enl[k]) val.textContent = enl[k].querySelector('b').textContent;
    var h = document.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.width = (h > 0 ? 100 * scrollY / h : 0) + '%';
  }
  addEventListener('scroll', marcar, { passive: true }); addEventListener('resize', marcar); marcar();
})();
</script>"""
indice_lat = ""
if APR:
    extra_css += apr.CSS
    items = "".join(
        f'<li><a href="#{i}"{f" data-paso={chr(34)}{i}{chr(34)}" if i in con_repaso else ""}><b>{html.escape(e)}</b>'
        f'{f"<span>{html.escape(t)}</span>" if t else ""}</a></li>' for i, e, t in indice)
    indice_lat = (f'<nav class="indice-lat" aria-label="Índice del documento"><div class="cab">Índice <b id="cuenta-entendidos"></b></div>'
                  f'<ol>{items}</ol></nav>\n')
    script_nav += apr.JS
if sin_envoltura:
    barra, pie, script_nav, indice_lat = "", "", "", ""

pagina = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(nombre_tab)}</title>
<link rel="icon" href="../assets/logo_atlasx.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Barlow+Condensed:wght@600;700&family=Barlow+Semi+Condensed:wght@500;600&display=swap">
<script>
window.MathJax = {{ tex: {{ inlineMath: [['$', '$']], displayMath: [['$$', '$$']] }}, svg: {{ fontCache: 'global' }}, options: {{ enableMenu: false }} }};
</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.min.js"></script>
<script>try{{var t=localStorage.getItem('atlas-tema');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<style>{estilo}{extra_css}</style>
</head>
<body>
{barra}
{indice_lat}<main class="doc" id="contenido" tabindex="-1">
<header class="intro">
  <div class="eyebrow">Atlas X · Propulsión · Motor sólido KNSB</div>
  <h1>{html.escape(titulo_doc)}</h1>
  {md2h(intro_md)}
</header>
{"".join(out)}
{pie}
</main>
{script_nav}
</body>
</html>
"""
if sin_envoltura:
    # versión para incrustar en otra página: sin doctype, html, head ni body
    for etq in ['<!doctype html>\n', '<html lang="es">\n', '<head>\n', '<meta charset="utf-8">\n',
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n',
                '</head>\n', '<body>\n', '</body>\n', '</html>\n']:
        pagina = pagina.replace(etq, "", 1)
    pagina = pagina.replace("</title>", '</title>\n<meta name="claude:viewport-fit-sides" content="cover">', 1)
open(salida, "w", encoding="utf-8").write(pagina)
print("ok", len(out), "bloques;", len(math), "fórmulas")
