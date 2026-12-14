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
  "name": "Pérez Aré & Horacek Abogados",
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
    {"@type": "Person", "name": "Daniel Horacek", "jobTitle": "Abogado", "sameAs": ["https://www.linkedin.com/in/daniel-agustin-horacek-57960b227/"]}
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
<meta property="og:site_name" content="Pérez Aré &amp; Horacek Abogados" />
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
<a class="brand" href="/">Pérez Aré &amp; Horacek Abogados</a>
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
<div><p class="foot__name">Pérez Aré &amp; Horacek Abogados</p><p>Chivilcoy, Buenos Aires · CABA y Provincia de Buenos Aires</p></div>
<nav aria-label="Pie">{nav}<a href="/notas/">Notas</a><a href="{wa()}" target="_blank" rel="noopener">WhatsApp</a><a href="mailto:{MAIL}">Mail</a><a href="{IG}" target="_blank" rel="noopener">Instagram</a><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></nav>
</div>
<div class="foot__legal"><p>© 2026 Pérez Aré &amp; Horacek Abogados</p><p>La información de este sitio es general y no reemplaza una consulta sobre tu caso.</p></div>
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
<h1>Pérez Aré &amp; Horacek Abogados</h1>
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
<div class="person"><p class="role">Abogado · Socio</p><h3>Dr. Daniel Horacek</h3><p>Abogado, socio del estudio.</p><p><a class="ulink" href="https://www.linkedin.com/in/daniel-agustin-horacek-57960b227/" target="_blank" rel="noopener">LinkedIn</a></p></div>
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
    write("/", head("Pérez Aré & Horacek Abogados | Penal, laboral, tránsito, familia y sucesiones · CABA y PBA",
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
<a class="crumb" href="/">← Pérez Aré &amp; Horacek Abogados</a>
<p class="eyebrow">Área {f["n"]} · CABA y Provincia de Buenos Aires</p>
<h1>{html.escape(f["name"])}</h1>
<p class="lede">{html.escape(f["lede"])}</p>
<div class="btns"><a class="btn" href="{wa(f['wa'])}" target="_blank" rel="noopener">Consultar por WhatsApp</a><a class="btn btn--ghost" href="mailto:{MAIL}">Escribir un mail</a></div>
</div>
</section>

<section class="sec" id="casos">
<div class="wrap grid">
<div class="sec__aside"><p class="sec__num">01</p><p class="eyebrow">Casos</p></div>
<div class="sec__main"><h2>Qué casos tomamos.</h2>{casos}</div>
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
<a class="crumb" href="/">← Pérez Aré &amp; Horacek Abogados</a>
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
    write("/notas/", head("Notas sobre penal, laboral, tránsito, familia y sucesiones | Pérez Aré & Horacek Abogados",
                          "Notas cortas del estudio Pérez Aré sobre derecho penal, despidos, accidentes de trabajo y de tránsito, familia y sucesiones.", "/notas/") + body + foot())

def nota_page(n):
    f = next(x for x in FUEROS if x["slug"] == n["fuero"])
    art_schema = {"@context": "https://schema.org", "@type": "Article", "headline": n["title"], "description": n["desc"],
                  "author": {"@type": "Organization", "name": "Pérez Aré & Horacek Abogados"}, "publisher": {"@type": "Organization", "name": "Pérez Aré & Horacek Abogados"},
                  "mainEntityOfPage": SITE + f"/notas/{n['slug']}/", "inLanguage": "es-AR"}
    body = f'''{bar(current="notas")}
<main id="contenido">
<section class="page-hero">
<div class="wrap">
<a class="crumb" href="/notas/">← Notas</a>
<p class="eyebrow"><a href="/{f['slug']}/" style="text-decoration:none">{html.escape(f["name"])}</a></p>
<h1 style="max-width:24ch">{html.escape(n["title"])}</h1>
<p class="meta">Lectura de {n["min"]} minutos · Pérez Aré &amp; Horacek Abogados</p>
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
    write(f"/notas/{n['slug']}/", head(f"{n['title']} | Pérez Aré & Horacek Abogados", n["desc"], f"/notas/{n['slug']}/", art_schema) + body + foot())

def extras():
    urls = ["/"] + [f"/{f['slug']}/" for f in FUEROS]  # /notas/ fuera hasta aprobar las notas
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#17171a"/><rect x="11" y="11" width="10" height="10" fill="#6b93f0"/></svg>\n')
    vj = {"cleanUrls": True, "trailingSlash": True,
          "headers": [{"source": "/(.*)", "headers": [{"key": "X-Robots-Tag", "value": "noindex, nofollow"}]}]} if PREVIEW else {"cleanUrls": True, "trailingSlash": True}
    open(os.path.join(OUT, "vercel.json"), "w").write(json.dumps(vj, indent=2) + "\n")
    nf = head("Página no encontrada | Pérez Aré & Horacek Abogados", "La página que buscás no existe.", "/404.html") + bar() + '''<main id="contenido"><section class="page-hero"><div class="wrap"><p class="eyebrow">Error 404</p><h1>Esta página no existe.</h1><p class="lede">Puede que el enlace haya cambiado.</p><div class="btns"><a class="btn" href="/">Ir al inicio</a></div></div></section></main>''' + foot()
    open(os.path.join(OUT, "404.html"), "w").write(nf)

home()
for f in FUEROS: fuero_page(f)
notas_index()
for n in NOTAS: nota_page(n)
extras()
print("ok")
