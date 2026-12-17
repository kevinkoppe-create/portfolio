"""Genera todas las páginas HTML del portfolio en español e inglés.

Uso (desde la carpeta del repo):  python3 scripts/generar.py

Los textos de cada proyecto están en scripts/proyectos.json y las imágenes
y videos de cada caso en scripts/modulos.json. Para cambiar un texto, editá
el JSON y volvé a correr este script.
"""
import json
import os
from html import escape

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROYECTOS = json.load(open(os.path.join(RAIZ, "scripts", "proyectos.json"), encoding="utf-8"))
MODULOS = json.load(open(os.path.join(RAIZ, "scripts", "modulos.json"), encoding="utf-8"))

EMAIL = "kevinkoppe@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/kevin-koppe"

T = {
    "es": {
        "lang": "es", "otro": "en", "otro_label": "EN", "base": "/",
        "rol": "Sr Content &amp; IA Product Designer",
        "hola": "Hola, soy <span class=\"subrayado\">Kevin</span>",
        "bajada": "Diseño productos digitales de punta a punta, combinando IA, datos y la magia de las palabras para que sean fáciles de usar.",
        "ubicacion": "Buenos Aires, Argentina",
        "nav": ["Sobre mí", "Proyectos", "Contacto"],
        "bloques": [("UX", "Producto y experiencia"), ("Publicidad", "Campañas y acciones"), ("PM", "Product Manager · Próximamente")],
        "sobre_etiqueta": "Sobre mí", "sobre_titulo": "Un poco de mi historia",
        "sobre_bajada": "Arranqué como redactor creativo en publicidad, hasta que la curiosidad me llevó a UX. Hace 6 años que diseño experiencias digitales que acercan la tecnología a la vida de las personas. Lo que me mueve: volver simple lo complejo.",
        "curio_etiqueta": "Curiosidades", "curio_titulo": "3 cosas que no cuento en LinkedIn",
        "curio_bajada": "La vida no es solo trabajo. También hago cosas nada más que para divertirme.",
        "curio": [
            ("viaje", "Soy casi influencer", "Hago contenido sobre mis viajes en @IG: recomendaciones, anécdotas y un poco de humor."),
            ("libro", "Leo mucho, de verdad", "Siempre tengo un libro conmigo: en la mesita de luz, en la mochila. Leo en todos lados, todo el tiempo."),
            ("deporte", "Amo el deporte, en todas sus formas", "Juego al básquet, hago ciclismo y trekking, y cada tanto me suman a algún partido de pádel."),
        ],
        "herramientas_titulo": "Mis herramientas",
        "recorrido": "Mi recorrido",
        "especialidad": "Mis especialidades",
        "skills": ["Diseño de producto", "Prototipado", "Storytelling", "Content System", "Voz y tono", "Principios de diseño", "Agentes IA", "Estrategia de producto"],
        "ux_titulo": "Proyectos de UX", "ux_bajada": "Casos de producto, con decisiones, aprendizajes y resultados.",
        "pub_titulo": "Campañas y acciones digitales", "pub_bajada": "Algo de lo que hice en mi etapa de redactor creativo.",
        "pm_titulo": "Product Manager", "pm_bajada": "Esta sección está en construcción. Muy pronto.",
        "historia": [("desafio", "El desafío"), ("idea", "La idea"), ("ejecucion", "La ejecución"), ("objetivo", "El objetivo"), ("resultados", "Resultados"), ("rol", "Mi rol")],
        "inicio": "Volver al inicio",
        "ver": "Ver caso", "volver": "Volver a proyectos", "siguiente": "Siguiente caso",
        "contacto_etiqueta": "Contacto", "contacto_titulo": "¿Charlamos un rato?",
        "contacto_bajada": "Si creés que puedo sumar valor en tu equipo o proyecto, escribime así nos conocemos.",
        "linkedin": "LinkedIn", "construido": "Construido por mí con",
    },
    "en": {
        "lang": "en", "otro": "es", "otro_label": "ES", "base": "/en/",
        "rol": "Sr Content &amp; AI Product Designer",
        "hola": "Hi, I'm <span class=\"subrayado\">Kevin</span>",
        "bajada": "I design digital products end to end, combining AI, data and the magic of words to make them easy to use.",
        "ubicacion": "Buenos Aires, Argentina",
        "nav": ["About", "Work", "Contact"],
        "bloques": [("UX", "Product & experience"), ("Advertising", "Campaigns & activations"), ("PM", "Product Manager · Coming soon")],
        "sobre_etiqueta": "About me", "sobre_titulo": "A bit of my story",
        "sobre_bajada": "I started out as a creative copywriter in advertising, until curiosity led me to UX. For the past 6 years I've been designing digital experiences that bring technology closer to people's lives. What drives me: making complex things simple.",
        "curio_etiqueta": "Fun facts", "curio_titulo": "3 things I don't share on LinkedIn",
        "curio_bajada": "Life isn't just work. I also do things purely for fun.",
        "curio": [
            ("viaje", "I'm almost an influencer", "I make content about my travels at @IG: tips, stories and a bit of humor."),
            ("libro", "I read a lot. Really", "There's always a book with me: on my nightstand, in my backpack. I read everywhere, all the time."),
            ("deporte", "I love sports, in every form", "I play basketball, go cycling and trekking, and every now and then I get pulled into a padel match."),
        ],
        "herramientas_titulo": "My tools",
        "recorrido": "Experience",
        "especialidad": "My specialties",
        "skills": ["Product design", "Prototyping", "Storytelling", "Content System", "Voice and tone", "Design principles", "AI agents", "Product strategy"],
        "ux_titulo": "UX work", "ux_bajada": "Product case studies, with decisions, learnings and results.",
        "pub_titulo": "Digital campaigns and activations", "pub_bajada": "Some of what I did back in my creative copywriter days.",
        "pm_titulo": "Product Manager", "pm_bajada": "This section is under construction. Coming soon.",
        "historia": [("desafio", "The challenge"), ("idea", "The idea"), ("ejecucion", "The execution"), ("objetivo", "The goal"), ("resultados", "Results"), ("rol", "My role")],
        "inicio": "Back to home",
        "ver": "View case", "volver": "Back to work", "siguiente": "Next case",
        "contacto_etiqueta": "Contact", "contacto_titulo": "Shall we chat?",
        "contacto_bajada": "If you think I can add value to your team or project, drop me a line and let's meet.",
        "linkedin": "LinkedIn", "construido": "Built by me with",
    },
}

# Recorrido: empresa y qué hice ahí (es, en).
RECORRIDO = [
    ("ueno bank", "Inversiones, cripto e impuestos", "Investments, crypto and taxes"),
    ("Adidas", "Experiencia en tienda", "In-store experience"),
    ("Naranja X", "Cuenta, tarjetas y seguros", "Account, cards and insurance"),
    ("Santander Tecnología", "Tarjeta, backoffice", "Cards, back office"),
    ("Digitas Argentina", "Creación de campañas publicitarias", "Advertising campaigns"),
]


INSTAGRAM = "https://www.instagram.com/kev.de.viaje/"

# Ilustraciones simples para las tarjetas de curiosidades.
ICONOS_CURIO = {
    "viaje": '<svg viewBox="0 0 120 80" aria-hidden="true"><path d="M14 38 L104 10 L74 70 L58 48 Z M58 48 L104 10" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M58 48 L56 66 L66 58" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/></svg>',
    "libro": '<svg viewBox="0 0 120 80" aria-hidden="true"><path d="M60 22 Q40 10 16 14 V64 Q40 60 60 70 Q80 60 104 64 V14 Q80 10 60 22 Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M60 22 V70" stroke="currentColor" stroke-width="5"/></svg>',
    "deporte": '<svg viewBox="0 0 120 80" aria-hidden="true"><circle cx="60" cy="40" r="28" fill="none" stroke="currentColor" stroke-width="5"/><path d="M32 40 H88 M60 12 V68 M40 20 Q52 40 40 60 M80 20 Q68 40 80 60" fill="none" stroke="currentColor" stroke-width="4"/></svg>',
}

# Herramientas con las que trabajo.
HERRAMIENTAS = ["Figma", "Claude Code", "GitHub", "Jira", "Confluence", "Google AI Studio", "NotebookLM"]


# URL de cada categoría. Evitamos "publicidad" en la URL porque los bloqueadores
# de anuncios (AdBlock, uBlock) bloquean cualquier dirección que contenga esa palabra.
RUTA = {"ux": "ux", "publicidad": "campanas"}


def cabecera(t, titulo, ruta_otro_idioma):
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titulo}</title>
  <meta name="description" content="Kevin Marc Koppe · {t['rol']}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="/styles.css">
</head>
<body>
  <header class="barra">
    <a class="marca" href="{t['base']}">Kevin Marc Koppe</a>
    <nav>
      <a href="{t['base']}#sobre-mi">{t['nav'][0]}</a>
      <a href="{t['base']}#proyectos">{t['nav'][1]}</a>
      <a href="{t['base']}#contacto">{t['nav'][2]}</a>
      <a class="idioma" href="{ruta_otro_idioma}">{t['otro_label']}</a>
    </nav>
  </header>
"""


ICONO_GITHUB = '<svg aria-hidden="true" viewBox="0 0 16 16" width="15" height="15"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'
ICONO_VERCEL = '<svg aria-hidden="true" viewBox="0 0 16 14" width="14" height="12"><path fill="currentColor" d="M8 0l8 14H0z"/></svg>'


def pie(t, contacto=True):
    """Pie de página. En las páginas de caso va sin la sección de contacto (contacto=False)."""
    botones = []
    if EMAIL:
        botones.append(f'<a class="cta principal" href="mailto:{EMAIL}">{EMAIL}</a>')
    if LINKEDIN:
        botones.append(f'<a class="cta" href="{LINKEDIN}" target="_blank" rel="noopener">{t["linkedin"]} ↗</a>')
    cuerpo = f"""<div class="contacto-cuerpo">
      <p class="contacto-etiqueta">{t['contacto_etiqueta']}</p>
      <h2>{t['contacto_titulo']}</h2>
      <p class="contacto-bajada">{t['contacto_bajada']}</p>
      <div class="contacto-links">{''.join(botones)}</div>
    </div>""" if contacto else ""
    return f"""
  <footer id="contacto" class="contacto{'' if contacto else ' solo-pie'}">
    {cuerpo}
    <div class="pie-final">
      <p>© 2026 Kevin Marc Koppe</p>
      <p class="hecho">{t['construido']}
        <a href="https://claude.com/claude-code" target="_blank" rel="noopener"><span aria-hidden="true">✳</span> Claude Code</a>
        <a href="https://github.com/kevinkoppe-create/portfolio" target="_blank" rel="noopener">{ICONO_GITHUB} GitHub</a>
        <a href="https://vercel.com" target="_blank" rel="noopener">{ICONO_VERCEL} Vercel</a>
      </p>
    </div>
  </footer>
</body>
</html>
"""


def url_caso(t, slug):
    return f"{t['base']}casos/{slug}/"


def tarjeta(t, p, i, total):
    return f"""
      <a class="caso" href="{url_caso(t, p['slug'])}">
        <div class="caso-img"><img src="/img/{p['cover']}" alt="{escape(p['titulo'][t['lang']])}" loading="lazy"></div>
        <div class="caso-texto">
          <p class="meta">{i}/{total} · {escape(p['cliente'])} · {p['anio']}</p>
          <h3>{escape(p['titulo'][t['lang']])}</h3>
          <p>{escape(p['resumen'][t['lang']])}</p>
          <span class="ver">{t['ver']} →</span>
        </div>
      </a>"""


def tarjeta_chica(t, p):
    return f"""
      <a class="mini" href="{url_caso(t, p['slug'])}">
        <div class="caso-img"><img src="/img/{p['cover']}" alt="{escape(p['titulo'][t['lang']])}" loading="lazy"></div>
        <p class="meta">{escape(p['tarjeta']['marca'])}</p>
        <h3>{escape(p['tarjeta']['titulo'][t['lang']])}</h3>
      </a>"""


def home(t):
    b = t["bloques"]
    ux = PROYECTOS["ux"]
    pub = PROYECTOS["publicidad"]
    recorrido = "".join(
        f'<li><strong>{e}</strong><span>{a_es if t["lang"] == "es" else a_en}</span></li>' for e, a_es, a_en in RECORRIDO
    )
    skills = "".join(f"<li>{s}</li>" for s in t["skills"])
    herramientas = "".join(f"<li>{h}</li>" for h in HERRAMIENTAS)
    ig = f'<a href="{INSTAGRAM}" target="_blank" rel="noopener">@kev.de.viaje</a>'
    colores = ["azul", "naranja", "negro"]
    curio = "".join(
        f'<article class="curio-card"><div class="curio-ilus {c}">{ICONOS_CURIO[k]}</div>'
        f'<h3>{titulo}</h3><p>{texto.replace("@IG", ig)}</p></article>'
        for (k, titulo, texto), c in zip(t["curio"], colores)
    )
    return cabecera(t, f"Kevin Marc Koppe · {t['rol']}", T[t["otro"]]["base"]) + f"""
  <main>
    <section class="hero">
      <div>
        <h1>{t['hola']}</h1>
        <p class="rol">{t['rol']}</p>
        <p class="bajada">{t['bajada']}</p>
        <p class="ubicacion">{t['ubicacion']}</p>
      </div>
      <div class="foto"><img src="/img/kevin.webp" alt="Kevin Marc Koppe" width="800" height="800"></div>
    </section>

    <section class="bloques" id="proyectos">
      <a class="bloque azul" href="{t['base']}ux/"><span class="grande">{b[0][0]}</span><span>{b[0][1]}</span></a>
      <a class="bloque naranja" href="{t['base']}{RUTA['publicidad']}/"><span class="grande">{b[1][0]}</span><span>{b[1][1]}</span></a>
      <div class="bloque negro pronto"><span class="grande">{b[2][0]}</span><span>{b[2][1]}</span></div>
    </section>

    <section class="sobre" id="sobre-mi">
      <p class="sobre-etiqueta">{t['sobre_etiqueta']}</p>
      <h2>{t['sobre_titulo']}</h2>
      <p class="sobre-bajada">{t['sobre_bajada']}</p>
      <div class="sobre-grid">
        <div class="panel"><p class="etiqueta">{t['recorrido']}</p><ul class="recorrido">{recorrido}</ul></div>
        <div class="panel"><p class="etiqueta">{t['especialidad']}</p><ul class="pills">{skills}</ul></div>
        <div class="panel"><p class="etiqueta">{t['herramientas_titulo']}</p><ul class="pills">{herramientas}</ul></div>
      </div>
    </section>

    <section class="curiosidades" id="curiosidades">
      <p class="sobre-etiqueta">{t['curio_etiqueta']}</p>
      <h2>{t['curio_titulo']}</h2>
      <p class="sobre-bajada">{t['curio_bajada']}</p>
      <div class="curio-grid">{curio}</div>
    </section>

  </main>
""" + pie(t)


def categoria(t, seccion):
    """Página con la lista de proyectos de una categoría (UX o Publicidad)."""
    lista = PROYECTOS[seccion]
    if seccion == "ux":
        etiqueta, titulo, bajada = "UX", t["ux_titulo"], t["ux_bajada"]
        cuerpo = "".join(tarjeta(t, p, i + 1, len(lista)) for i, p in enumerate(lista))
    else:
        etiqueta, titulo, bajada = t["bloques"][1][0], t["pub_titulo"], t["pub_bajada"]
        cuerpo = f'<div class="grilla tres">{"".join(tarjeta_chica(t, p) for p in lista)}</div>'
    return cabecera(t, f"{titulo} · Kevin Marc Koppe", f"{T[t['otro']]['base']}{RUTA[seccion]}/") + f"""
  <main class="seccion categoria">
    <a class="volver" href="{t['base']}#proyectos">← {t['inicio']}</a>
    <p class="etiqueta">{etiqueta}</p>
    <h1>{titulo}</h1>
    <p class="seccion-bajada">{bajada}</p>
    {cuerpo}
  </main>
""" + pie(t)


def modulo(slug, m, lang="es"):
    if m["t"] == "grupo":
        # Etapa de una campaña: encabezado, copy y sus videos lado a lado.
        videos = "".join(modulo(slug, i, lang) for i in m["items"])
        # Etiqueta: "Etapa N" para campañas por etapas, o un texto propio (ej. "Stories").
        etapa = m["etiqueta"][lang] if m.get("etiqueta") else ("Etapa" if lang == "es" else "Stage") + f' {m["n"]}'
        # Con "cols", las piezas van en una grilla de columnas iguales (imágenes y animaciones).
        clase = f'etapa-videos grilla-{m["cols"]}' if m.get("cols") else "etapa-videos"
        return (f'<section class="etapa"><div class="etapa-cabeza"><p class="etiqueta">{etapa}</p><h2>{escape(m["titulo"][lang])}</h2>'
                f'<p>{escape(m["copy"][lang])}</p></div><div class="{clase}">{videos}</div></section>')
    if m["t"] == "img":
        return f'<img src="/casos/{slug}/{m["src"]}" alt="" loading="lazy">'
    if m["t"] == "clip":
        return f'<video src="/casos/{slug}/{m["src"]}" controls preload="metadata" playsinline></video>'
    if m["t"] == "video":
        return f'<video src="/casos/{slug}/{m["src"]}" autoplay loop muted playsinline></video>'
    formato = f' {m["formato"]}' if m.get("formato") else ""
    return f'<div class="marco-video{formato}"><iframe src="{escape(m["src"])}" allow="autoplay; fullscreen" allowfullscreen loading="lazy"></iframe></div>'


def caso(t, p, siguiente, seccion):
    lang = t["lang"]
    cuerpo = "\n      ".join(modulo(p["slug"], m, lang) for m in MODULOS[p["slug"]])
    # Si el caso agrupa sus videos por etapas, van sin el marco blanco de los módulos.
    contenedor = "etapas" if any(m["t"] == "grupo" for m in MODULOS[p["slug"]]) else "modulos"
    # Bloques de historia (desafío, idea, ejecución, objetivo, resultados, mi rol): solo aparecen si tienen texto.
    # Los resultados van aparte, debajo de las cards y destacados.
    historia = "".join(
        f'<div class="historia-item"><p class="etiqueta">{nombre}</p><p>{escape(p[clave][lang])}</p></div>'
        for clave, nombre in t["historia"] if p.get(clave) and clave != "resultados"
    )
    historia = f'<div class="historia">{historia}</div>' if historia else ""
    if p.get("resultados"):
        r = p["resultados"]
        nombre = dict(t["historia"])["resultados"]
        if r.get("metricas"):
            cifras = "".join(
                f'<div class="metrica"><strong>{escape(m["n"][lang])}</strong><span>{escape(m[lang])}</span></div>'
                for m in r["metricas"]
            )
            contenido = f'<div class="metricas">{cifras}</div>'
        else:
            contenido = f'<p>{escape(r[lang])}</p>'
        historia += f'<div class="resultados"><p class="etiqueta">{nombre}</p>{contenido}</div>'
    return cabecera(t, f"{escape(p['titulo'][lang])} · Kevin Marc Koppe", url_caso(T[t['otro']], p["slug"])) + f"""
  <main class="caso-pagina">
    <a class="volver" href="{t['base']}{RUTA[seccion]}/">← {t['volver']}</a>
    <p class="meta">{escape(p['cliente'])}{' · ' + p['anio'] if p['anio'] else ''}</p>
    <h1>{escape(p['titulo'][lang])}</h1>
    <p class="bajada">{escape(p['resumen'][lang])}</p>
    {historia}
    <div class="{contenedor}">
      {cuerpo}
    </div>
    <a class="siguiente" href="{url_caso(t, siguiente['slug'])}">
      <span>{t['siguiente']}</span>
      <strong>{escape(siguiente['titulo'][lang])} →</strong>
    </a>
  </main>
""" + pie(t, contacto=False)


def escribir(ruta, html):
    ruta = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(html)


for t in T.values():
    carpeta = "" if t["lang"] == "es" else "en/"
    escribir(carpeta + "index.html", home(t))
    for seccion in ("ux", "publicidad"):
        escribir(f"{carpeta}{RUTA[seccion]}/index.html", categoria(t, seccion))
    for seccion, lista in (("ux", PROYECTOS["ux"]), ("publicidad", PROYECTOS["publicidad"])):
        for i, p in enumerate(lista):
            escribir(f"{carpeta}casos/{p['slug']}/index.html", caso(t, p, lista[(i + 1) % len(lista)], seccion))

print("Listo: páginas generadas en español e inglés.")
