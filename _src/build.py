# -*- coding: utf-8 -*-
import os, json, html
from urllib.parse import quote
from content import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PREVIEW = False  # producción (True = vista previa noindex)

def wa(text=None):
    return f"https://wa.me/{WA}" + (f"?text={quote(text)}" if text else "")

FONTS = '''<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" />'''

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.21-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.69.63.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2.01-1.41.25-.69.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.89 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.41"/></svg>'

LEGAL_SCHEMA = {
  "@context": "https://schema.org",
  "@type": "LegalService",
  "name": "Pérez Aré Abogados",
  "url": SITE + "/",
  "image": SITE + "/og.jpg",
  "telephone": "+5492346699176",
  "email": MAIL,
  "address": {"@type": "PostalAddress", "addressLocality": "Chivilcoy", "addressRegion": "Buenos Aires", "addressCountry": "AR"},
  "areaServed": [{"@type": "AdministrativeArea", "name": "Ciudad Autónoma de Buenos Aires"}, {"@type": "AdministrativeArea", "name": "Provincia de Buenos Aires"}],
  "knowsAbout": ["Derecho penal", "Derecho laboral", "Accidentes de trabajo", "Accidentes de tránsito", "Derecho de familia", "Sucesiones"],
  "sameAs": [IG, LI],
  "employee": [
    {"@type": "Person", "name": "Juan José Pérez Aré", "jobTitle": "Abogado"},
    {"@type": "Person", "name": "Daniel Horacek", "jobTitle": "Abogado"}
  ]
}

def head(title, desc, path, extra_schema=None):
    canon = SITE + path
    # Notas siguen como borrador hasta que Joche las apruebe: noindex aunque el sitio esté en producción
    robots = '<meta name="robots" content="noindex, nofollow" />' if PREVIEW else ('<meta name="robots" content="noindex, follow" />' if path.startswith("/notas") else '<meta name="robots" content="index, follow" />')
    schemas = [LEGAL_SCHEMA] + ([extra_schema] if extra_schema else [])
    sj = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    t, d = html.escape(title), html.escape(desc)
    return f'''<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{t}</title>
<meta name="description" content="{d}" />
{robots}
<meta name="theme-color" content="#17171a" />
<link rel="canonical" href="{canon}" />
<meta property="og:type" content="website" />
<meta property="og:locale" content="es_AR" />
<meta property="og:site_name" content="Pérez Aré Abogados" />
<meta property="og:title" content="{t}" />
<meta property="og:description" content="{d}" />
<meta property="og:url" content="{canon}" />
<meta property="og:image" content="{SITE}/og.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
{sj}
{FONTS}
<link rel="stylesheet" href="/assets/site.css" />
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<div class="x-progress" aria-hidden="true"></div>
'''

def bar(home=False, current=None):
    p = "" if home else "/"
    items = [(f"{p}#areas", "Áreas", None)] + [(f"/{f['slug']}/", f["short"], f["slug"]) for f in FUEROS] + [("/notas/", "Notas", "notas"), (f"{p}#estudio", "El estudio", None), (f"{p}#contacto", "Contacto", None)]
    links = "".join(f'<a href="{h}"' + (' aria-current="page"' if c and c == current else "") + f'>{l}</a>' for h, l, c in items)
    return f'''<header class="bar">
<div class="wrap">
<a class="brand" href="/">Pérez Aré Abogados</a>
<nav aria-label="Secciones" id="menu">{links}</nav>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menú</button>
<a class="btn" href="{wa('Hola, quiero pedir una consulta con el estudio.')}" target="_blank" rel="noopener">WhatsApp</a>
</div>
</header>
'''

def foot():
    nav = "".join(f'<a href="/{f["slug"]}/">{f["short"]}</a>' for f in FUEROS)
    return f'''<footer class="foot">
<div class="wrap">
<div class="foot__top">
<div><p class="foot__name">Pérez Aré Abogados</p><p>Chivilcoy, Buenos Aires · CABA y Provincia de Buenos Aires</p></div>
<nav aria-label="Pie">{nav}<a href="/notas/">Notas</a><a href="{wa()}" target="_blank" rel="noopener">WhatsApp</a><a href="mailto:{MAIL}">Mail</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></nav>
</div>
<div class="foot__legal"><p>© 2026 Pérez Aré Abogados</p><p>La información de este sitio es general y no reemplaza una consulta sobre tu caso.</p></div>
</div>
</footer>
<a class="fab" href="{wa('Hola, quiero pedir una consulta con el estudio.')}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{WA_SVG}</a>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''

def ul(items, cls="checklist"):
    return f'<ul class="{cls}">' + "".join(f"<li>{html.escape(i)}</li>" for i in items) + "</ul>"

def plazos_list(plazos):
    out = '<ol class="tech">'
    for i, (stage, h, p, refs) in enumerate(plazos, 1):
        ref = ('<p class="tech__ref">' + "".join(f"<span>{html.escape(r)}</span>" for r in refs) + "</p>") if refs else ""
        out += f'<li><p class="tech__n">{i:02d}</p><div class="tech__body"><p class="tech__stage">{html.escape(stage)}</p><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div>{ref}</li>'
    return out + "</ol>"

def notas_list(notas):
    fmap = {f["slug"]: f["short"] for f in FUEROS}
    return '<ul class="notes">' + "".join(
        f'<li><a href="/notas/{n["slug"]}/"><span class="notes__f">{fmap[n["fuero"]]}</span><span class="notes__t">{html.escape(n["title"])}<span class="draft">Borrador</span></span></a></li>' for n in notas) + "</ul>"

PSICO_BLOCK = f'''<aside class="quote" aria-label="Para abogados">
<p class="eyebrow">Para abogados</p>
<div><p><strong>¿Sos abogado y necesitás un perito psicólogo de parte?</strong>Las pericias psicológicas las hacemos desde el Estudio Psicojurídico Pérez Aré.</p><p><a class="ulink" href="{PSICO}" target="_blank" rel="noopener">Ir a estudiopsicojuridico.com.ar</a></p></div>
</aside>'''

def write(path, content):
    full = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

# ---------- Inicio ----------
def home():
    cards = "".join(f'''<a class="card" href="/{f['slug']}/"><p class="card__k">{f['n']}</p><h3>{html.escape(f['name'])}</h3><p>{html.escape(f['card'])}</p><p class="more">Ver qué casos tomamos</p></a>''' for f in FUEROS)
    # un plazo por fuero
    sel = []
    for f in FUEROS:
        idx = {"penal": 0, "laboral": 1, "transito": 1, "familia": 0, "sucesiones": 2}[f["slug"]]
        st, h, p, refs = f["plazos"][idx]
        sel.append((f["short"], h, p, refs))
    marquee_items = ["Penal", "Despidos", "Accidentes de trabajo y ART", "Accidentes de tránsito", "Familia", "Sucesiones", "CABA y Provincia de Buenos Aires"]
    grp = "".join(f"<span>{m}</span><span>·</span>" for m in marquee_items)
    body = f'''{bar(home=True)}
<main id="contenido">
<section class="hero" id="top">
<div class="hero__copy">
<p class="eyebrow">Estudio jurídico · Chivilcoy · CABA y Provincia de Buenos Aires</p>
<h1>Pérez Aré Abogados</h1>
<p class="hero__sub">Penal, laboral, accidentes de tránsito, familia y sucesiones.</p>
<p class="hero__sub2">Te decimos qué se puede hacer con tu caso, qué riesgos tiene y cuánto puede llevar.</p>
<div class="notice" aria-label="Cómo pedir una consulta">
<p class="tag">Primera consulta</p>
<p><strong>La consulta tiene honorarios.</strong> Te los informamos antes de coordinar el día y el horario.</p>
<a class="btn" href="{wa('Hola, quiero pedir una consulta con el estudio.')}" target="_blank" rel="noopener">Pedir una consulta por WhatsApp</a>
</div>
<p class="hero__meta">Dr. Juan José Pérez Aré · Dr. Daniel Horacek</p>
</div>
<figure class="hero__photo"><img src="/assets/hero.jpg" srcset="/assets/hero-900.jpg 900w, /assets/hero.jpg 1312w" sizes="(max-width: 900px) 100vw, 50vw" width="1312" height="816" alt="Escritorio de madera con expedientes atados, junto a una ventana" /></figure>
</section>

<div class="x-marquee" role="presentation"><div class="x-marquee__track"><p class="x-marquee__group">{grp}</p><p class="x-marquee__group" aria-hidden="true">{grp}</p></div></div>

<section class="sec" id="areas">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">01</p><p class="eyebrow">Áreas</p></div>
<div class="sec__main">
<div><h2>En qué podemos ayudarte.</h2><p class="sec__sub">En cada área vas a encontrar qué casos tomamos, qué traer a la primera consulta y los plazos que no conviene dejar pasar.</p></div>
</div>
<div class="cards cards--5" style="grid-column: 1 / -1">{cards}</div>
<p class="calc-strip" style="grid-column: 1 / -1"><span class="eyebrow">Calculadoras orientativas</span><a class="ulink" href="/calculadora-art/">Accidente de trabajo</a><a class="ulink" href="/calculadora-transito/">Accidente de tránsito</a></p>
</div>
</section>

<section class="sec sec--dark" id="plazos">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">02</p><p class="eyebrow">Plazos</p></div>
<div class="sec__main">
<div><h2>Algunos plazos que corren aunque no lo sepas.</h2><p class="sec__sub">Son plazos generales. El de tu caso puede ser distinto: por eso conviene consultar temprano.</p></div>
{plazos_list(sel)}
</div>
</div>
</section>

<section class="sec" id="consulta">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">03</p><p class="eyebrow">La consulta</p></div>
<div class="sec__main"><h2>Cómo es la primera consulta.</h2></div>
<ol class="flow" style="grid-column: 1 / -1">
<li><p class="flow__n">01</p><p class="eyebrow">Contacto</p><h3>Nos escribís</h3><p>Por <a class="ulink" href="{wa('Hola, quiero pedir una consulta con el estudio.')}" target="_blank" rel="noopener">WhatsApp</a> o <a class="ulink" href="mailto:{MAIL}">mail</a>, con dos o tres líneas sobre lo que pasó.</p></li>
<li><p class="flow__n">02</p><p class="eyebrow">Turno</p><h3>Coordinamos</h3><p>Te informamos el honorario de la consulta y acordamos día y horario.</p></li>
<li><p class="flow__n">03</p><p class="eyebrow">Consulta</p><h3>Revisamos tus papeles</h3><p>Y te decimos qué se puede hacer, qué riesgos tiene y cuánto puede llevar.</p></li>
<li><p class="flow__n">04</p><p class="eyebrow">Después</p><h3>Vos decidís</h3><p>Si querés avanzar, te pasamos el presupuesto del caso.</p></li>
</ol>
</div>
</section>

<section class="sec sec--warm" id="estudio">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">04</p><p class="eyebrow">El estudio</p></div>
<div class="sec__main">
<div><h2>Quiénes somos.</h2><p class="sec__sub">Un estudio con base en Chivilcoy que trabaja en CABA y en la Provincia de Buenos Aires.</p></div>
<div class="people">
<div class="person"><p class="role">Abogado · Socio</p><h3>Dr. Juan José Pérez Aré</h3><p>Abogado (UNLZ), matriculado en la Provincia de Buenos Aires y en CABA. También es psicólogo (UBA) y perito psicólogo de oficio desde 2017. Esa práctica en pericias le sirve en los casos donde se discute una lesión, un daño o una incapacidad.</p><p><a class="ulink" href="{LI}" target="_blank" rel="noopener">LinkedIn</a></p></div>
<div class="person"><p class="role">Abogado · Socio</p><h3>Dr. Daniel Horacek</h3><p>Abogado, socio del estudio.</p></div>
</div>
<table class="sheet"><tbody>
<tr><th scope="row">Abogacía</th><td><ul><li>Universidad Nacional de Lomas de Zamora (UNLZ)</li><li>Matrícula en la Provincia de Buenos Aires</li><li><span class="mono">CPACF T° 149 F° 264</span> (CABA)</li></ul></td></tr>
<tr><th scope="row">Psicología</th><td><ul><li>Universidad de Buenos Aires (UBA)</li><li>Perito psicólogo de oficio desde 2017</li></ul></td></tr>
</tbody></table>
{PSICO_BLOCK}
</div>
</div>
</section>

<section class="sec" id="notas">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">05</p><p class="eyebrow">Notas</p></div>
<div class="sec__main">
<div><h2>Notas cortas para entender tu situación.</h2></div>
{notas_list([n for i, n in enumerate(NOTAS) if i % 2 == 0])}
<div><a class="btn btn--ghost" href="/notas/">Ver todas las notas</a></div>
</div>
</div>
</section>

<section class="sec" id="contacto">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">06</p><p class="eyebrow">Contacto</p></div>
<div class="sec__main">
<div><h2>Contanos tu caso.</h2><p class="sec__sub">Escribinos y te respondemos para coordinar la consulta.</p></div>
<div class="contact">
<a href="{wa('Hola, quiero pedir una consulta con el estudio.')}" target="_blank" rel="noopener"><span class="eyebrow">WhatsApp</span><span class="contact__v">+54 9 2346 69-9176</span></a>
<a href="mailto:{MAIL}"><span class="eyebrow">Mail</span><span class="contact__v">{MAIL}</span></a>
<a href="{IG}" target="_blank" rel="noopener"><span class="eyebrow">Instagram</span><span class="contact__v">@perezareabogados</span></a>
<a href="{LI}" target="_blank" rel="noopener"><span class="eyebrow">LinkedIn</span><span class="contact__v">Juan José Pérez Aré</span></a>
</div>
</div>
</div>
</section>
</main>
'''
    write("/", head("Pérez Aré Abogados | Penal, laboral, tránsito, familia y sucesiones · CABA y PBA",
                    "Estudio jurídico en Chivilcoy con atención en CABA y Provincia de Buenos Aires. Derecho penal, despidos y accidentes de trabajo, accidentes de tránsito, familia y sucesiones.", "/") + body + foot())

# ---------- Páginas de fuero ----------
def fuero_page(f):
    notas = [n for n in NOTAS if n["fuero"] == f["slug"]]
    if "casos_cols" in f:
        casos = '<div class="cols">' + "".join(f"<div><h3>{html.escape(t)}</h3>{ul(items)}</div>" for t, items in f["casos_cols"]) + "</div>"
    else:
        casos = ul(f["casos"])
    others = "".join(f'<a class="card" href="/{o["slug"]}/"><p class="card__k">{o["n"]}</p><h3>{html.escape(o["name"])}</h3><p>{html.escape(o["card"])}</p></a>' for o in FUEROS if o["slug"] != f["slug"])
    body = f'''{bar(current=f["slug"])}
<main id="contenido">
<section class="page-hero">
<div class="wrap">
<a class="crumb" href="/">← Pérez Aré Abogados</a>
<p class="eyebrow">Área {f["n"]} · CABA y Provincia de Buenos Aires</p>
<h1>{html.escape(f["name"])}</h1>
<p class="lede">{html.escape(f["lede"])}</p>
<div class="btns"><a class="btn" href="{wa(f['wa'])}" target="_blank" rel="noopener">Consultar por WhatsApp</a><a class="btn btn--ghost" href="mailto:{MAIL}">Escribir un mail</a></div>
</div>
</section>

<section class="sec" id="casos">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">01</p><p class="eyebrow">Casos</p></div>
<div class="sec__main"><h2>Qué casos tomamos.</h2>{casos}{calc_link_block(f)}</div>
</div>
</section>

<section class="sec sec--warm" id="que-traer">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">02</p><p class="eyebrow">Primera consulta</p></div>
<div class="sec__main"><div><h2>Qué traer a la primera consulta.</h2><p class="sec__sub">Si no tenés todo, vení igual. Con lo que haya empezamos.</p></div>{ul(f["traer"])}
<p class="note">La consulta tiene honorarios. Te los informamos antes de coordinar.</p></div>
</div>
</section>

<section class="sec sec--dark" id="plazos">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">03</p><p class="eyebrow">Plazos</p></div>
<div class="sec__main"><div><h2>Plazos que no conviene dejar pasar.</h2><p class="sec__sub">Son reglas generales. Cada caso puede tener otros plazos: consultá apenas puedas.</p></div>{plazos_list(f["plazos"])}
<div><a class="btn" href="{wa(f['wa'])}" target="_blank" rel="noopener">Consultar por WhatsApp</a></div></div>
</div>
</section>

<section class="sec" id="notas">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">04</p><p class="eyebrow">Notas</p></div>
<div class="sec__main"><h2>Para leer antes de la consulta.</h2>{notas_list(notas)}</div>
</div>
</section>

<section class="sec sec--warm" id="otras">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">05</p><p class="eyebrow">Otras áreas</p></div>
<div class="sec__main"><h2>También trabajamos en:</h2></div>
<div class="cards" style="grid-column: 1 / -1">{others}</div>
</div>
</section>
</main>
'''
    write(f"/{f['slug']}/", head(f["title"], f["desc"], f"/{f['slug']}/") + body + foot())

# ---------- Notas ----------
def notas_index():
    groups = ""
    for f in FUEROS:
        ns = [n for n in NOTAS if n["fuero"] == f["slug"]]
        groups += f'<div><h3 style="font-weight:600;font-size:20px;margin-bottom:12px"><a class="ulink" href="/{f["slug"]}/">{html.escape(f["name"])}</a></h3>{notas_list(ns)}</div>'
    body = f'''{bar(current="notas")}
<main id="contenido">
<section class="page-hero">
<div class="wrap">
<a class="crumb" href="/">← Pérez Aré Abogados</a>
<p class="eyebrow">Notas</p>
<h1>Notas</h1>
<p class="lede">Textos cortos para entender tu situación antes de la consulta.</p>
</div>
</section>
<div class="banner"><div class="wrap"><strong>Borradores de ejemplo.</strong> Estas notas están pendientes de revisión del estudio antes de publicarse.</div></div>
<section class="sec">
<div class="wrap" style="display:grid;gap:48px;max-width:900px">{groups}</div>
</section>
</main>
'''
    write("/notas/", head("Notas sobre penal, laboral, tránsito, familia y sucesiones | Pérez Aré Abogados",
                          "Notas cortas del estudio Pérez Aré sobre derecho penal, despidos, accidentes de trabajo y de tránsito, familia y sucesiones.", "/notas/") + body + foot())

def nota_page(n):
    f = next(x for x in FUEROS if x["slug"] == n["fuero"])
    art_schema = {"@context": "https://schema.org", "@type": "Article", "headline": n["title"], "description": n["desc"],
                  "author": {"@type": "Organization", "name": "Pérez Aré Abogados"}, "publisher": {"@type": "Organization", "name": "Pérez Aré Abogados"},
                  "mainEntityOfPage": SITE + f"/notas/{n['slug']}/", "inLanguage": "es-AR"}
    body = f'''{bar(current="notas")}
<main id="contenido">
<section class="page-hero">
<div class="wrap">
<a class="crumb" href="/notas/">← Notas</a>
<p class="eyebrow"><a href="/{f['slug']}/" style="text-decoration:none">{html.escape(f["name"])}</a></p>
<h1 style="max-width:24ch">{html.escape(n["title"])}</h1>
<p class="meta">Lectura de {n["min"]} minutos · Pérez Aré Abogados</p>
</div>
</section>
<div class="banner"><div class="wrap"><strong>Borrador de ejemplo.</strong> Texto pendiente de revisión del estudio. No publicado.</div></div>
<article class="art">
<div class="wrap">
{n["body"].strip()}
<div class="cta">
<p class="note" style="color:var(--stone)">Esta nota es información general. Tu caso puede tener particularidades que cambian la respuesta.</p>
<div class="btns"><a class="btn" href="{wa(f['wa'])}" target="_blank" rel="noopener">Consultar por WhatsApp</a><a class="btn btn--ghost" href="/{f['slug']}/">Ver {html.escape(f["short"].lower())}</a></div>
</div>
</div>
</article>
</main>
'''
    write(f"/notas/{n['slug']}/", head(f"{n['title']} | Pérez Aré Abogados", n["desc"], f"/notas/{n['slug']}/", art_schema) + body + foot())

# ---------- Calculadoras ----------
AVISO = "Es una estimación orientativa. No es asesoramiento ni garantiza un resultado; cada caso depende de la prueba y de la pericia."

def calc_link_block(f):
    if "calc" not in f: return ""
    href, t, d = f["calc"]
    return f'<a class="calc-link" href="{href}"><span class="eyebrow">Herramienta</span><span class="calc-link__t">{html.escape(t)}</span><span class="calc-link__d">{html.escape(d)}</span></a>'

def calc_cta(wa_text):
    return f'''<section class="sec sec--dark" id="contacto">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">03</p><p class="eyebrow">Tu caso</p></div>
<div class="sec__main">
<div><h2>El número final depende de la prueba.</h2><p class="sec__sub">Contanos qué pasó y te decimos cómo seguir. La consulta tiene honorarios: te los informamos antes de coordinar.</p></div>
<div class="btns"><a class="btn" href="{FORM}" target="_blank" rel="noopener">Contanos tu caso</a><a class="btn btn--ghost" href="{wa(wa_text)}" target="_blank" rel="noopener">Escribir por WhatsApp</a></div>
</div>
</div>
</section>'''

def calc_page(path, title, desc, eyebrow, h1, lede, form_html, result_html, how_html, wa_text, back):
    body = f'''{bar()}
<main id="contenido">
<section class="page-hero">
<div class="wrap">
<a class="crumb" href="{back[0]}">← {html.escape(back[1])}</a>
<p class="eyebrow">{html.escape(eyebrow)}</p>
<h1>{html.escape(h1)}</h1>
<p class="lede">{html.escape(lede)}</p>
</div>
</section>
<div class="banner banner--calc" role="note"><div class="wrap"><strong>Importante.</strong> {html.escape(AVISO)}</div></div>

<section class="sec" id="calculadora">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">01</p><p class="eyebrow">Calculadora</p></div>
<div class="sec__main">
<div class="calc">
<form class="calc__form" novalidate>{form_html}
<p class="calc__priv">El cálculo se hace en tu navegador. No guardamos ni enviamos ningún dato.</p>
</form>
<div class="calc__out" aria-live="polite">{result_html}</div>
</div>
</div>
</div>
</section>

<section class="sec sec--warm" id="como-se-calcula">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">02</p><p class="eyebrow">Cómo se calcula</p></div>
<div class="sec__main">{how_html}</div>
</div>
</section>

{calc_cta(wa_text)}
</main>
'''
    page = head(title, desc, path) + body + foot()
    page = page.replace('<script src="/assets/site.js" defer></script>', '<script src="/assets/site.js" defer></script>\n<script src="/assets/calc.js" defer></script>')
    write(path, page)

def field(id_, label, inp, hint=""):
    h = f'<p class="field__hint" id="{id_}-h">{hint}</p>' if hint else ""
    return f'<div class="field"><label for="{id_}">{label}</label>{inp}{h}</div>'

def money_input(id_):
    return f'<div class="field__money"><span aria-hidden="true">$</span><input id="{id_}" name="{id_}" type="text" inputmode="numeric" autocomplete="off" placeholder="0" aria-describedby="{id_}-h" required /></div>'

def pct_block(ranges):
    opts = "".join(f'<option value="{v}">{html.escape(l)}</option>' for v, l in ranges)
    return f'''<fieldset class="field field--set"><legend>¿Sabés el porcentaje de incapacidad?</legend>
<div class="seg"><label><input type="radio" name="sabe" value="si" checked /> <span>Sí</span></label><label><input type="radio" name="sabe" value="no" /> <span>No, todavía no</span></label></div>
<div class="field" data-when="si"><label for="pct">Porcentaje de incapacidad</label><div class="field__pct"><input id="pct" name="pct" type="number" inputmode="decimal" min="1" max="100" step="0.1" placeholder="10" aria-describedby="pct-h" /><span aria-hidden="true">%</span></div><p class="field__hint" id="pct-h">El que fijó la comisión médica, la ART o una pericia. Mostramos un margen alrededor, porque puede cambiar.</p></div>
<div class="field" data-when="no" hidden><label for="rango">Gravedad aproximada</label><select id="rango" name="rango">{opts}</select><p class="field__hint">Son rangos orientativos. El porcentaje real lo define la comisión médica o la pericia.</p></div>
</fieldset>'''

def calc_art():
    P = ART_PISO
    fmt = lambda n: f"{n:,}".replace(",", ".")
    form = (field("vib", "Sueldo bruto mensual promedio", money_input("vib"), "El promedio de lo que cobrabas en bruto el último año, antes de descuentos.")
            + field("edad", "Edad al momento del accidente", '<input id="edad" name="edad" type="number" inputmode="numeric" min="16" max="90" placeholder="40" required />')
            + pct_block([("1-10", "Leve (hasta 10 %)"), ("10-30", "Moderada (10 a 30 %)"), ("30-50", "Importante (30 a 50 %)"), ("50.1-65.9", "Grave (más de 50 % y menos de 66 %)"), ("66-100", "Total (66 % o más)")])
            + '''<fieldset class="field field--set"><legend>¿Fue en el camino de ida o vuelta del trabajo (in itinere)?</legend>
<div class="seg"><label><input type="radio" name="itinere" value="no" checked /> <span>No, fue en el trabajo</span></label><label><input type="radio" name="itinere" value="si" /> <span>Sí, en el trayecto</span></label></div></fieldset>
<button class="btn" type="submit">Calcular</button>''')
    result = f'''<div class="calc__empty"><p class="eyebrow">Resultado</p><p>Completá los datos para ver un rango orientativo.</p></div>
<div class="calc__res" hidden data-calc="art" data-piso="{P['piso_ilp']}" data-adic-parcial="{P['adic_parcial']}" data-adic-total="{P['adic_total']}" data-min-art3="{P['min_art3_total']}">
<p class="eyebrow">Rango orientativo</p>
<p class="calc__range"><span data-out="lo"></span><span class="calc__sep">a</span><span data-out="hi"></span></p>
<p class="calc__basis" data-out="basis"></p>
<table class="calc__tbl"><thead><tr><th scope="col">Concepto</th><th scope="col">Desde</th><th scope="col">Hasta</th></tr></thead><tbody data-out="rows"></tbody></table>
<p class="calc__msg" data-out="msg"></p>
<p class="calc__aviso">{html.escape(AVISO)}</p>
</div>'''
    how = f'''<div><h2>La fórmula de la Ley de Riesgos del Trabajo.</h2><p class="sec__sub">Es la tarifa que paga la ART. Se compara con un piso mínimo y se cobra el monto más alto.</p></div>
<table class="sheet"><tbody>
<tr><th scope="row">Fórmula</th><td><p class="mono">53 × sueldo mensual × % de incapacidad × (65 ÷ edad)</p><p>Ley 24.557, art. 14, ap. 2, inc. a). Si la incapacidad es total (66 % o más), no se multiplica por el porcentaje (art. 15, ap. 2).</p></td></tr>
<tr><th scope="row">Piso mínimo</th><td><p class="mono">$ {fmt(P['piso_ilp'])} × % de incapacidad</p><p>{P['norma']} (Boletín Oficial del {P['bo']}), para accidentes o enfermedades cuya primera manifestación sea entre el {P['desde']} y el {P['hasta']}. Se actualiza cada seis meses por RIPTE. Si tu accidente fue antes, rige el piso de esa fecha.</p></td></tr>
<tr><th scope="row">20 % adicional</th><td><p>Se suma un 20 % por otros daños. No corresponde cuando el accidente fue en el trayecto (in itinere).</p><p>Ley 26.773, art. 3.</p></td></tr>
<tr><th scope="row">Compensación adicional</th><td><p>Si la incapacidad es mayor al 50 % y menor al 66 %, se suman $ {fmt(P['adic_parcial'])}. Si es total, $ {fmt(P['adic_total'])}.</p><p>Ley 24.557, art. 11, ap. 4, según {P['norma']}.</p></td></tr>
<tr><th scope="row">Qué no incluye</th><td><p>Intereses, salarios caídos, prestaciones médicas ni un reclamo por la vía civil. Tampoco descuenta lo que la ART ya te haya pagado.</p></td></tr>
</tbody></table>
<aside class="quote" aria-label="Daño psicológico"><p class="eyebrow">Daño psicológico</p><div><p><strong>Un accidente también puede dejar secuelas psicológicas.</strong>En el estudio trabaja un abogado que además es psicólogo y perito: sabemos cómo se prueba ese daño y cómo se discute el porcentaje.</p></div></aside>'''
    calc_page("/calculadora-art/",
              "Calculadora de indemnización por accidente de trabajo (ART) | Pérez Aré Abogados",
              "Calculá un rango orientativo de la indemnización por accidente de trabajo o enfermedad profesional según la Ley 24.557, con el piso mínimo vigente de la SRT.",
              "Laboral · Accidentes de trabajo", "Calculadora de accidente de trabajo",
              "Un rango aproximado de lo que puede corresponder por una incapacidad permanente, según la tarifa de la Ley de Riesgos del Trabajo.",
              form, result, how, "Hola, usé la calculadora de accidente de trabajo y quiero consultar mi caso.", ("/laboral/", "Laboral"))

def calc_transito():
    form = (field("edad", "Edad", '<input id="edad" name="edad" type="number" inputmode="numeric" min="16" max="74" placeholder="35" required />')
            + field("ing", "Ingreso mensual", money_input("ing"), "Lo que ganabas por mes antes del accidente. Si no tenés ingresos formales, poné un estimado: igual se reclama.")
            + '''<fieldset class="field field--set"><legend>¿Cobrás aguinaldo?</legend>
<div class="seg"><label><input type="radio" name="sac" value="si" checked /> <span>Sí</span></label><label><input type="radio" name="sac" value="no" /> <span>No</span></label></div></fieldset>'''
            + pct_block([("1-10", "Leve (hasta 10 %)"), ("10-30", "Moderada (10 a 30 %)"), ("30-50", "Importante (30 a 50 %)"), ("50-100", "Grave (más de 50 %)")]).replace("¿Sabés el porcentaje de incapacidad?", "¿Sabés el porcentaje de incapacidad física?")
            + '''<fieldset class="field field--set"><legend>¿Te quedaron secuelas psicológicas?</legend>
<p class="field__hint">Por ejemplo: miedo a manejar o a cruzar la calle, insomnio, angustia, sobresaltos.</p>
<div class="seg seg--3"><label><input type="radio" name="psi" value="no" checked /> <span>No</span></label><label><input type="radio" name="psi" value="leve" /> <span>Leves</span></label><label><input type="radio" name="psi" value="moderado" /> <span>Moderadas</span></label></div></fieldset>
<button class="btn" type="submit">Calcular</button>''')
    result = f'''<div class="calc__empty"><p class="eyebrow">Resultado</p><p>Completá los datos para ver un rango orientativo.</p></div>
<div class="calc__res" hidden data-calc="transito">
<p class="eyebrow">Incapacidad sobreviniente · rango orientativo</p>
<p class="calc__range"><span data-out="lo"></span><span class="calc__sep">a</span><span data-out="hi"></span></p>
<p class="calc__basis" data-out="basis"></p>
<table class="calc__tbl"><thead><tr><th scope="col">Dato</th><th scope="col">Desde</th><th scope="col">Hasta</th></tr></thead><tbody data-out="rows"></tbody></table>
<div class="calc__extra"><p class="eyebrow">Además se reclaman</p><ul data-out="extra"></ul></div>
<p class="calc__aviso">{html.escape(AVISO)}</p>
</div>'''
    how = '''<div><h2>La incapacidad sobreviniente, como renta capitalizada.</h2><p class="sec__sub">Se calcula el capital que, invertido a una tasa pura, compensaría lo que la incapacidad te resta por año hasta el final de tu vida productiva. Es el criterio de fórmulas como Vuoto y Méndez.</p></div>
<table class="sheet"><tbody>
<tr><th scope="row">Fórmula</th><td><p class="mono">A × (1 − (1 + i)<sup>−n</sup>) ÷ i</p><p>Código Civil y Comercial, art. 1746.</p></td></tr>
<tr><th scope="row">A</th><td><p>Ingreso anual × porcentaje de incapacidad. El ingreso anual es el mensual por 13 si cobrás aguinaldo, o por 12 si no.</p></td></tr>
<tr><th scope="row">i</th><td><p>4 % anual, una tasa pura que usan muchos tribunales.</p></td></tr>
<tr><th scope="row">n</th><td><p>Años que faltan hasta los 75.</p></td></tr>
<tr><th scope="row">Qué no incluye</th><td><p>Daño psicológico, daño moral, gastos médicos y de traslado, tratamiento futuro, daños al vehículo ni intereses. Cada juzgado aplica su propio criterio y puede usar otra fórmula, otra edad límite u otra tasa.</p></td></tr>
</tbody></table>
<div class="prose"><h3 class="calc__h3">Daño psicológico y daño moral</h3>
<p>Un choque puede dejar secuelas que no se ven: miedo a manejar o a viajar, insomnio, angustia, irritabilidad. Si se prueban, se reclaman: la incapacidad psíquica que determine la pericia, el costo del tratamiento y el daño moral, que es el sufrimiento que causó el hecho.</p>
<p>No damos una cifra para estos rubros porque dependen de la pericia psicológica y del criterio de cada juzgado.</p></div>
<aside class="quote" aria-label="Daño psicológico"><p class="eyebrow">Daño psicológico</p><div><p><strong>Este daño hay que probarlo bien.</strong>En el estudio trabaja un abogado que además es psicólogo y perito: sabemos cómo se prueba el daño psicológico y qué mira una pericia.</p></div></aside>'''
    calc_page("/calculadora-transito/",
              "Calculadora de indemnización por accidente de tránsito | Pérez Aré Abogados",
              "Calculá un rango orientativo de la incapacidad sobreviniente por un accidente de tránsito con la fórmula de renta capitalizada (art. 1746 CCyC).",
              "Accidentes de tránsito", "Calculadora de accidente de tránsito",
              "Un rango aproximado de la incapacidad sobreviniente por las lesiones de un choque o un atropello.",
              form, result, how, "Hola, usé la calculadora de accidente de tránsito y quiero consultar mi caso.", ("/transito/", "Accidentes de tránsito"))

def extras():
    urls = ["/"] + [f"/{f['slug']}/" for f in FUEROS] + ["/calculadora-art/", "/calculadora-transito/"]  # /notas/ fuera hasta aprobar las notas
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#17171a"/><rect x="11" y="11" width="10" height="10" fill="#6b93f0"/></svg>\n')
    vj = {"cleanUrls": True, "trailingSlash": True,
          "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]} if PREVIEW else {"cleanUrls": True, "trailingSlash": True}
    open(os.path.join(OUT, "vercel.json"), "w").write(json.dumps(vj, indent=2) + "\n")
    nf = head("Página no encontrada | Pérez Aré Abogados", "La página que buscás no existe.", "/404.html") + bar() + '''<main id="contenido"><section class="page-hero"><div class="wrap"><p class="eyebrow">Error 404</p><h1>Esta página no existe.</h1><p class="lede">Puede que el enlace haya cambiado.</p><div class="btns"><a class="btn" href="/">Ir al inicio</a></div></div></section></main>''' + foot()
    open(os.path.join(OUT, "404.html"), "w").write(nf)

home()
for f in FUEROS: fuero_page(f)
notas_index()
for n in NOTAS: nota_page(n)
calc_art()
calc_transito()
extras()
print("ok")
