"""Contenido de aprendizaje de la guía: glosario, preguntas de repaso y calculadoras.

Cada documento puede tener un archivo aprendizaje/<mismo nombre>.md, escrito en
texto simple para que cualquiera del equipo lo edite por pull request. Formato:

    ## Glosario
    - **factor de seguridad**: cuántas veces ... (paso 17)

    ## Paso 17
    ### Pregunta: ¿por qué ...?
    - [ ] opción incorrecta :: por qué no
    - [x] opción correcta :: por qué sí

    ### Prueba tú: título de la calculadora
    Una frase que explica qué se explora.
    - entrada `P` Presión de diseño [MPa] = 3.0 (1 a 6, paso 0.1)
    - resultado `sigma` Esfuerzo circunferencial [MPa] = P*D/(2*t)
    - criterio `FS >= 2` El factor de seguridad es al menos 2

Las expresiones son de JavaScript y pueden usar sqrt, ceil, PI, min, max, etc.,
y los resultados anteriores de la misma calculadora.

md_a_html.py usa este módulo: marca la primera aparición de cada término del
glosario en cada paso y agrega al final del paso el bloque "Comprueba lo que
entendiste", con el botón "Lo entendí" que guarda el progreso en el navegador.
"""
import html
import re

RE_ENTRADA = re.compile(r"^- entrada `(\w+)` (.+?) \[(.*?)\] = ([-\d.]+) \(([-\d.]+) a ([-\d.]+), paso ([\d.]+)\)\s*$")
RE_RESULTADO = re.compile(r"^- resultado `(\w+)` (.+?) \[(.*?)\] = (.+?)\s*$")
RE_CRITERIO = re.compile(r"^- criterio `(.+?)` (.+?)\s*$")
RE_OPCION = re.compile(r"^- \[( |x|X)\] (.+?) :: (.+?)\s*$")
RE_GLOSARIO = re.compile(r"^- \*\*(.+?)\*\*:\s*(.+?)\s*$")


def leer(ruta):
    """Devuelve {"glosario": [(término, definición)], "pasos": {título: [bloques]}}."""
    datos = {"glosario": [], "pasos": {}}
    seccion, bloque = None, None
    for linea in open(ruta, encoding="utf-8").read().splitlines():
        if linea.startswith("## "):
            seccion, bloque = linea[3:].strip(), None
            if seccion != "Glosario":
                datos["pasos"].setdefault(seccion, [])
            continue
        if seccion is None or not linea.strip() or linea.lstrip().startswith("<!--"):
            continue
        if seccion == "Glosario":
            m = RE_GLOSARIO.match(linea)
            if m:
                datos["glosario"].append((m.group(1), m.group(2)))
            continue
        if linea.startswith("### Pregunta:"):
            bloque = {"tipo": "pregunta", "texto": linea[len("### Pregunta:"):].strip(), "opciones": []}
            datos["pasos"][seccion].append(bloque)
        elif linea.startswith("### Prueba tú:"):
            bloque = {"tipo": "calculadora", "titulo": linea[len("### Prueba tú:"):].strip(), "nota": "",
                      "entradas": [], "resultados": [], "criterios": []}
            datos["pasos"][seccion].append(bloque)
        elif bloque and bloque["tipo"] == "pregunta" and RE_OPCION.match(linea):
            m = RE_OPCION.match(linea)
            bloque["opciones"].append((m.group(1).lower() == "x", m.group(2), m.group(3)))
        elif bloque and bloque["tipo"] == "calculadora":
            for regex, clave in ((RE_ENTRADA, "entradas"), (RE_RESULTADO, "resultados"), (RE_CRITERIO, "criterios")):
                m = regex.match(linea)
                if m:
                    bloque[clave].append(m.groups())
                    break
            else:
                bloque["nota"] += (" " if bloque["nota"] else "") + linea.strip()
    return datos


def _en_linea(texto, md2h):
    """Markdown en línea (negritas, código, fórmulas) sin el <p> que agrega md2h."""
    h = md2h(texto)
    return h[3:-4] if h.startswith("<p>") and h.endswith("</p>") else h


def marcar_glosario(fragmento, glosario):
    """Marca la primera aparición de cada término dentro de párrafos, listas y celdas,
    fuera de etiquetas y de fórmulas."""
    hechos = set()

    def en_bloque(m):
        abre, cuerpo, cierra = m.group(1), m.group(2), m.group(3)
        for termino, definicion in glosario:
            if termino in hechos:
                continue
            patron = re.compile(r"(?<![\wÁÉÍÓÚáéíóúñÑ])(%s)(?![\wÁÉÍÓÚáéíóúñÑ])" % re.escape(termino), re.I)
            # se vuelve a partir en cada término para no tocar etiquetas, fórmulas ni marcas ya puestas
            partes = re.split(r"(<span class=\"glos\".*?</span>|<[^>]+>|\$\$.+?\$\$|\$[^$]+\$)", cuerpo, flags=re.S)
            for i, p in enumerate(partes):
                if p and not p.startswith(("<", "$")) and patron.search(p):
                    d = html.escape(re.sub(r"<[^>]+>", "", definicion), quote=True)
                    partes[i] = patron.sub(lambda t: f'<span class="glos" tabindex="0" data-def="{d}">{t.group(1)}</span>', p, count=1)
                    hechos.add(termino)
                    break
            cuerpo = "".join(partes)
        return abre + cuerpo + cierra

    return re.sub(r"(<(?:p|li|td)(?: [^>]*)?>)(.*?)(</(?:p|li|td)>)", en_bloque, fragmento, flags=re.S)


def bloque_repaso(ident, bloques, md2h, url_editar=""):
    if not bloques:
        return ""
    partes = []
    for n, b in enumerate(bloques):
        uid = f"{ident}-{n}"
        if b["tipo"] == "pregunta":
            ops = "".join(
                f'<label class="op"><input type="radio" name="{uid}" data-ok="{int(ok)}">'
                f'<span class="op-t">{_en_linea(t, md2h)}</span>'
                f'<span class="op-exp">{_en_linea(e, md2h)}</span></label>'
                for ok, t, e in b["opciones"])
            partes.append(f'<div class="preg"><p class="preg-t"><b>Pregunta.</b> {_en_linea(b["texto"], md2h)}</p>{ops}</div>')
        else:
            ent = "".join(
                f'<label class="ent"><span>{_en_linea(nom, md2h)}</span>'
                f'<input type="range" min="{lo}" max="{hi}" step="{st}" value="{v}" data-var="{var}">'
                f'<input type="number" min="{lo}" max="{hi}" step="{st}" value="{v}" data-var="{var}" aria-label="{html.escape(re.sub("[$`*]", "", nom))}">'
                f'<small>{html.escape(u)}</small></label>'
                for var, nom, u, v, lo, hi, st in b["entradas"])
            res = "".join(
                f'<div class="res-c"><span>{_en_linea(nom, md2h)}</span><b data-res="{var}" data-expr="{html.escape(ex, quote=True)}">—</b><small>{html.escape(u)}</small></div>'
                for var, nom, u, ex in b["resultados"])
            cri = "".join(f'<div class="cri" data-cri="{html.escape(ex, quote=True)}"><i></i>{_en_linea(t, md2h)}</div>' for ex, t in b["criterios"])
            nota = f'<p class="calc-n">{_en_linea(b["nota"], md2h)}</p>' if b["nota"] else ""
            partes.append(f'<div class="calc"><p class="calc-t"><b>Prueba tú.</b> {_en_linea(b["titulo"], md2h)}</p>{nota}'
                          f'<div class="calc-g"><div class="ents">{ent}</div><div class="ress">{res}{cri}</div></div></div>')
    return (f'<section class="repaso" aria-label="Comprueba lo que entendiste">'
            f'<div class="repaso-cab"><span class="etq">Comprueba lo que entendiste</span></div>{"".join(partes)}'
            f'<div class="repaso-pie"><button class="entendi" type="button" data-entendi="{ident}"><span class="ico">✓</span> <span class="txt">Lo entendí</span></button>'
            f'{f"<a class={chr(34)}proponer{chr(34)} href={chr(34)}{url_editar}{chr(34)}>¿Se te ocurre una pregunta mejor? Propónla</a>" if url_editar else ""}</div></section>')


CSS = """
/* ---- Aprendizaje: glosario, repaso, calculadoras e índice lateral ---- */
.glos { border-bottom: 2px dotted var(--acento); cursor: help; position: relative; }
.glos-tip { position: fixed; z-index: 60; width: min(320px, calc(100vw - 24px)); padding: 10px 12px; background: var(--logo-n); color: #fff; font: 400 .88rem/1.45 var(--font-texto);
  border-radius: 8px; box-shadow: 0 10px 24px rgba(6, 13, 51, .3); pointer-events: none; opacity: 0; transition: opacity .12s; }
.glos-tip.ver { opacity: 1; }
.glos-tip b { display: block; font-family: var(--font-dato); font-size: .74rem; letter-spacing: .1em; text-transform: uppercase; color: #ffd6d4; margin-bottom: 2px; }
:root[data-theme="dark"] .glos-tip { background: #1d2a5c; }
.glos:focus { outline: none; background: var(--acento-suave); }
.repaso { border-top: 1px solid var(--linea); padding: 20px 24px 24px; display: flex; flex-direction: column; gap: 18px; background: color-mix(in srgb, var(--acento-suave) 35%, var(--hoja)); }
.repaso-cab .etq { font-family: var(--font-dato); font-size: .78rem; letter-spacing: .12em; text-transform: uppercase; color: var(--marca); font-weight: 600; }
.preg, .calc { background: var(--hoja); border: 1px solid var(--linea); border-radius: 10px; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px; }
.preg-t, .calc-t { margin: 0; font-size: 1.02rem; }
.preg-t b, .calc-t b { font-family: var(--font-display); text-transform: uppercase; letter-spacing: .04em; color: var(--acento); }
.op { display: grid; grid-template-columns: auto 1fr; gap: 4px 10px; align-items: start; padding: 10px 12px; border: 1px solid var(--linea); border-radius: 8px; cursor: pointer; }
.op:hover { border-color: var(--acento); }
.op input { margin-top: 5px; accent-color: var(--acento); }
.op-exp { display: none; grid-column: 2; font-size: .92rem; color: var(--tenue); }
.op.elegida .op-exp { display: block; }
.op.elegida.bien { border-color: var(--ok); background: color-mix(in srgb, var(--ok) 10%, var(--hoja)); }
.op.elegida.mal { border-color: var(--marca); background: color-mix(in srgb, var(--marca) 8%, var(--hoja)); }
.op.elegida.bien .op-exp { color: var(--tinta); }
.calc-n { margin: 0; color: var(--tenue); font-size: .94rem; }
.calc-g { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 16px; }
.ents { display: flex; flex-direction: column; gap: 8px; }
.ent { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr) 80px 44px; gap: 8px; align-items: center; font-size: .92rem; }
.ent input[type=range] { width: 100%; accent-color: var(--acento); }
.ent input[type=number] { width: 100%; padding: 4px 6px; border: 1px solid var(--linea); border-radius: 6px; background: var(--papel); color: var(--tinta); font: inherit; font-variant-numeric: tabular-nums; }
.ent small, .res-c small { color: var(--tenue); }
.ress { display: flex; flex-direction: column; gap: 6px; padding: 12px 14px; border-radius: 8px; background: var(--acento-suave); }
.res-c { display: grid; grid-template-columns: 1fr auto 44px; gap: 8px; align-items: baseline; font-size: .92rem; }
.res-c b { font-family: var(--font-display); font-size: 1.35rem; font-variant-numeric: tabular-nums; }
.cri { display: flex; gap: 8px; align-items: center; font-size: .9rem; font-weight: 600; }
.cri i { width: 18px; height: 18px; border-radius: 50%; display: grid; place-items: center; font-style: normal; font-size: .75rem; color: #fff; background: var(--tenue); }
.cri.si i { background: var(--ok); } .cri.si i::before { content: "✓"; }
.cri.no i { background: var(--marca); } .cri.no i::before { content: "✕"; }
.cri.no { color: var(--marca); }
.repaso-pie { display: flex; flex-wrap: wrap; gap: 12px 20px; align-items: center; }
.proponer { font-size: .88rem; color: var(--tenue); }
.entendi { display: inline-flex; gap: 8px; align-items: center; padding: 10px 18px; border-radius: 8px; border: 2px solid var(--acento); background: var(--hoja); color: var(--acento); font: 700 1rem var(--font-display); text-transform: uppercase; letter-spacing: .05em; cursor: pointer; }
.entendi:hover { background: var(--acento-suave); }
.entendi.hecho { background: var(--ok); border-color: var(--ok); color: #fff; }
.indice-lat { display: none; }
@media (min-width: 1380px) {
  .indice-lat { display: flex; flex-direction: column; gap: 6px; position: fixed; top: 76px; left: 16px; width: 236px; max-height: calc(100vh - 96px); overflow-y: auto; padding: 14px; border: 1px solid var(--linea); border-radius: 12px; background: var(--hoja); }
  .doc, .barra-in { margin-left: max(272px, calc((100vw - 1212px) / 2)); margin-right: auto; }
  .indice-lat .cab { font-family: var(--font-dato); font-size: .72rem; letter-spacing: .12em; text-transform: uppercase; color: var(--tenue); display: flex; justify-content: space-between; }
  .indice-lat .cab b { color: var(--ok); }
  .indice-lat ol { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 2px; }
  .indice-lat a { display: grid; grid-template-columns: 18px 1fr; gap: 0 6px; padding: 6px 8px; border-radius: 6px; text-decoration: none; color: var(--tinta); font-size: .86rem; line-height: 1.3; border-left: 3px solid transparent; }
  .indice-lat a b { font-weight: 600; grid-column: 2; } .indice-lat a span { grid-column: 2; color: var(--tenue); font-size: .8rem; }
  .indice-lat a::before { content: "○"; grid-row: 1; color: var(--tenue); }
  .indice-lat a.entendido::before { content: "✓"; color: var(--ok); font-weight: 700; }
  .indice-lat a.activo { background: var(--acento-suave); border-left-color: var(--acento); }
  .indice-lat a:hover { background: var(--papel); }
}
@media (max-width: 780px) { .calc-g { grid-template-columns: 1fr; } .ent { grid-template-columns: 1fr 70px 40px; } .ent span { grid-column: 1 / -1; } .repaso { padding: 16px; } }
"""

JS = """<script>
(function () {
  var KEY = 'atlas-progreso', pagina = location.pathname.split('/').pop() || 'index.html';
  function leer() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function guardar(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }
  function pintar() {
    var d = leer()[pagina] || {}, total = 0, hechos = 0;
    document.querySelectorAll('[data-entendi]').forEach(function (b) {
      var si = !!d[b.dataset.entendi]; total++; if (si) hechos++;
      b.classList.toggle('hecho', si); b.querySelector('.txt').textContent = si ? 'Entendido' : 'Lo entendí';
    });
    document.querySelectorAll('.indice-lat a[data-paso]').forEach(function (a) { a.classList.toggle('entendido', !!d[a.dataset.paso]); });
    var c = document.getElementById('cuenta-entendidos'); if (c) c.textContent = total ? hechos + '/' + total : '';
  }
  document.querySelectorAll('[data-entendi]').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = leer(); t[pagina] = t[pagina] || {}; var id = b.dataset.entendi;
      if (t[pagina][id]) delete t[pagina][id]; else t[pagina][id] = new Date().toISOString().slice(0, 10);
      guardar(t); pintar();
    });
  });
  document.querySelectorAll('.preg').forEach(function (p) {
    p.addEventListener('change', function (e) {
      p.querySelectorAll('.op').forEach(function (o) { o.classList.remove('elegida', 'bien', 'mal'); });
      var o = e.target.closest('.op'); o.classList.add('elegida', e.target.dataset.ok === '1' ? 'bien' : 'mal');
    });
  });
  var NOMBRES = Object.getOwnPropertyNames(Math);
  function evaluar(expr, vars) {
    var n = NOMBRES.concat(Object.keys(vars)), v = NOMBRES.map(function (k) { return Math[k]; }).concat(Object.values(vars));
    try { return Function.apply(null, n.concat('return (' + expr + ');')).apply(null, v); } catch (e) { return NaN; }
  }
  function fmt(x) { if (!isFinite(x)) return '—'; var a = Math.abs(x); return x.toLocaleString('es-CO', { maximumFractionDigits: a >= 100 ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : 3 }); }
  document.querySelectorAll('.calc').forEach(function (c) {
    function calcular() {
      var vars = {};
      c.querySelectorAll('input[type=number]').forEach(function (i) { vars[i.dataset.var] = parseFloat(i.value); });
      c.querySelectorAll('[data-res]').forEach(function (r) { var x = evaluar(r.dataset.expr, vars); vars[r.dataset.res] = x; r.textContent = fmt(x); });
      c.querySelectorAll('[data-cri]').forEach(function (r) { var ok = evaluar(r.dataset.cri, vars); r.classList.toggle('si', !!ok); r.classList.toggle('no', !ok); });
    }
    c.querySelectorAll('.ent').forEach(function (e) {
      var r = e.querySelector('input[type=range]'), n = e.querySelector('input[type=number]');
      r.addEventListener('input', function () { n.value = r.value; calcular(); });
      n.addEventListener('input', function () { r.value = n.value; calcular(); });
    });
    calcular();
  });
  var tip = document.createElement('div'); tip.className = 'glos-tip'; tip.setAttribute('role', 'tooltip'); document.body.appendChild(tip);
  function ver(e) {
    var g = e.target.closest('.glos'); if (!g) return;
    tip.innerHTML = ''; var t = document.createElement('b'); t.textContent = g.textContent; tip.appendChild(t); tip.appendChild(document.createTextNode(g.dataset.def));
    var r = g.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
    tip.style.left = Math.max(12, Math.min(r.left, innerWidth - w - 12)) + 'px';
    tip.style.top = (r.bottom + 8 + h < innerHeight ? r.bottom + 8 : r.top - h - 8) + 'px';
    tip.classList.add('ver');
  }
  function ocultar(e) { if (e.target.closest && e.target.closest('.glos')) tip.classList.remove('ver'); }
  document.addEventListener('mouseover', ver); document.addEventListener('focusin', ver);
  document.addEventListener('mouseout', ocultar); document.addEventListener('focusout', ocultar);
  addEventListener('scroll', function () { tip.classList.remove('ver'); }, { passive: true });
  // índice lateral: resalta el paso que se está leyendo
  var enlaces = [].slice.call(document.querySelectorAll('.indice-lat a'));
  function activo() {
    var actual = null;
    enlaces.forEach(function (a) { var s = document.getElementById(a.getAttribute('href').slice(1)); if (s && s.getBoundingClientRect().top < innerHeight * 0.35) actual = a; });
    enlaces.forEach(function (a) { a.classList.toggle('activo', a === actual); });
  }
  if (enlaces.length) { addEventListener('scroll', activo, { passive: true }); activo(); }
  pintar();
})();
</script>"""
