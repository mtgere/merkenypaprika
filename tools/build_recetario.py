"""Genera recetario/index.html a partir de los datos de las recetas.
Uso: python3 tools/build_recetario.py
"""
import json, html
from pathlib import Path

BASE = "https://merkenypaprika.com"
E = html.escape

RECETAS = [
    dict(id="pebre", img="pebre", grupo="merken", tag="Receta 01 · Chile", title="Pebre con merkén",
         intro="La salsa fresca de la mesa chilena, con el ahumado del sur. Va con pan amasado, choclo, empanadas o cualquier carne a la parrilla.",
         tiempo="15 min + 15 de reposo", prep="PT15M", total="PT30M", porciones=4, cocina="Chilena", categoria="Salsa",
         alt="Ilustración: una mano moja marraqueta en un cuenco de greda con pebre con merkén, con la cordillera de los Andes al fondo",
         ing=["3 tomates perita","1 cebolla blanca chica","1 atado chico de cilantro","1 diente de ajo","1 cdita de merkén","3 cdas de aceite de oliva","1 cda de jugo de limón o vinagre","Sal, a gusto"],
         pasos=["Cortá los tomates en cubos chicos, sin semillas.","Picá la cebolla bien fina y enjuagala en agua fría: pierde el picor fuerte.","Picá el cilantro y el ajo, y mezclá todo en un bol.","Sumá el merkén, el aceite y el limón. Probá antes de salar: el merkén ya trae sal.","Dejalo reposar 15 minutos para que se junten los sabores."],
         truco="Escurrí los tomates antes de mezclar: el pebre queda firme y no se agua en el plato."),
    dict(id="papas-al-horno", img="papas", grupo="merken", tag="Receta 02 · Chile", title="Papas al horno con merkén",
         intro="Gajos crocantes por fuera, con el merkén en dos tiempos.",
         tiempo="50 min", prep="PT10M", cook="PT40M", total="PT50M", porciones=4, cocina="Chilena", categoria="Acompañamiento",
         alt="Ilustración: una mano espolvorea merkén sobre una fuente de papas al horno en gajos con romero",
         ing=["1 kg de papas","3 cdas de aceite","1½ cdita de merkén","1 cdita de sal gruesa","Romero, opcional"],
         pasos=["Prendé el horno a 220 °C.","Cortá las papas en gajos, con cáscara, y secalas bien con un repasador.","Mezclá el aceite con 1 cdita de merkén, la sal y el romero, y bañá las papas.","Horneá en una sola capa 35 a 40 minutos, dándolas vuelta a la mitad.","Al sacarlas, espolvoreá la ½ cdita de merkén que queda."],
         truco="La segunda tanda de merkén, al final, es la que perfuma: el calor del horno apaga una parte del ahumado."),
    dict(id="provoleta", img="provoleta", grupo="merken", tag="Receta 03 · Chile · Buenos Aires", title="Provoleta con merkén",
         intro="El clásico de la parrilla porteña, con acento del sur de Chile.",
         tiempo="15 min", prep="PT5M", cook="PT10M", total="PT15M", porciones=2, cocina="Argentina", categoria="Entrada",
         alt="Ilustración: provoleta con merkén dorándose en una sartén de hierro sobre la parrilla con brasas",
         ing=["1 provoleta de 2 cm de alto","1 cdita de merkén","1 cdita de orégano seco","Aceite de oliva","Pan, para acompañar"],
         pasos=["Dejá la provoleta en la heladera hasta el último momento: fría, se derrite menos.","Calentá bien una plancha, una sartén de hierro o la parrilla.","Dorala 3 a 4 minutos por lado, hasta que tenga costra.","Pasala al plato, espolvoreá el merkén y el orégano y terminá con un hilo de aceite."],
         truco="Si la hacés en la parrilla, usá un provoletero o una lata de hierro para que no se escurra."),
    dict(id="gulyas", img="gulyas", grupo="paprika", tag="Receta 04 · Hungría", title="Gulyás",
         intro="La sopa de los pastores húngaros. Más sopa que guiso, y la paprika como base de todo.",
         tiempo="2 h", prep="PT20M", cook="PT1H40M", total="PT2H", porciones=6, cocina="Húngara", categoria="Plato principal",
         alt="Ilustración: olla de hierro de gulyás colgada de un trípode sobre el fuego en la llanura húngara, con un pozo de balancín y el sol al fondo",
         ing=["800 g de carnaza o roast beef","2 cebollas","2 cdas de manteca o grasa","2 cdas de paprika dulce","1 cdita de alcaravea (o comino)","2 dientes de ajo","1 morrón rojo y 2 tomates","3 papas y 2 zanahorias","1,5 l de agua o caldo","Sal y pimienta, a gusto"],
         pasos=["Rehogá las cebollas picadas en la manteca hasta que estén doradas.","Sacá la olla del fuego, sumá la paprika y mezclá 30 segundos.","Sumá la carne en cubos y un chorrito de agua, y recién ahí volvé al fuego. Así la paprika no se pega ni se quema.","Agregá el agua, la alcaravea y el ajo, y cociná 1 hora a fuego bajo.","Sumá el morrón, los tomates, las papas y las zanahorias en cubos y cociná 40 minutos más. Ajustá la sal."],
         truco="El paso 2 es todo el secreto: con fuego fuerte, la paprika se quema y amarga el plato entero."),
    dict(id="pollo-a-la-paprika", img="pollo", grupo="paprika", tag="Receta 05 · Hungría · Paprikás csirke", title="Pollo a la paprika",
         intro="Pollo en salsa cremosa de paprika: el plato de domingo en Hungría.",
         tiempo="1 h", prep="PT15M", cook="PT45M", total="PT1H", porciones=4, cocina="Húngara", categoria="Plato principal",
         alt="Ilustración: un gallo junto a una olla de pollo a la paprika con crema, bajo una ristra de pimientos secos",
         ing=["8 muslos o 1 pollo trozado","2 cebollas","2 cdas de aceite","2 cdas de paprika dulce","1 morrón y 1 tomate","300 ml de caldo","200 g de crema","1 cda de harina","1 cda de jugo de limón","Sal, a gusto"],
         pasos=["Rehogá las cebollas picadas en el aceite hasta que estén transparentes.","Fuera del fuego, sumá la paprika y mezclá.","Agregá el pollo, el morrón y el tomate picados y el caldo. Tapá y cociná 40 minutos.","Mezclá la crema con la harina y el limón, sumala a la olla y cociná 5 minutos más, sin que hierva."],
         truco="En Hungría lo sirven con nokedli, unos ñoquis chiquitos. Con fideos cortos o arroz queda igual de bien."),
    dict(id="korozott", img="korozott", grupo="paprika", tag="Receta 06 · Hungría", title="Körözött",
         intro="El untable de queso y paprika que no falta en una picada húngara.",
         tiempo="10 min + 1 h de heladera", prep="PT10M", total="PT1H10M", porciones=6, cocina="Húngara", categoria="Untable",
         alt="Ilustración: rebanada de pan de centeno con körözött, el untable húngaro de queso y paprika, con verdeo y rabanitos",
         ing=["250 g de ricota bien escurrida (en Hungría se hace con túró)","100 g de manteca blanda","1 cda de paprika dulce","2 cebollas de verdeo","Sal, a gusto","Alcaravea o comino, opcional"],
         pasos=["Pisá la ricota con la manteca hasta que quede lisa.","Sumá la paprika, el verdeo bien picado y la sal.","Si te gusta, agregá una pizca de alcaravea o comino.","Llevá a la heladera 1 hora y serví con pan negro y rabanitos."],
         truco="Para una versión con picor, cambiá la mitad de la paprika dulce por picante."),
]

URL = f"{BASE}/recetario/"

def schema():
    graph = []
    for r in RECETAS:
        d = {"@type": "Recipe", "@id": f"{URL}#{r['id']}", "name": r["title"], "description": r["intro"],
             "image": f"{BASE}/img/recetas/{r['img']}.webp", "author": {"@type": "Organization", "name": "Merkén & Paprika", "url": f"{BASE}/"},
             "recipeCuisine": r["cocina"], "recipeCategory": r["categoria"], "recipeYield": f"{r['porciones']} porciones",
             "prepTime": r["prep"], "totalTime": r["total"],
             "keywords": "merkén" if r["grupo"] == "merken" else "paprika",
             "recipeIngredient": r["ing"],
             "recipeInstructions": [{"@type": "HowToStep", "text": p} for p in r["pasos"]],
             "url": f"{URL}#{r['id']}"}
        if r.get("cook"): d["cookTime"] = r["cook"]
        graph.append(d)
    graph.append({"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Merkén & Paprika", "item": f"{BASE}/"},
        {"@type": "ListItem", "position": 2, "name": "Recetario", "item": URL}]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)

def receta(r):
    ing = "".join(f"<li>{E(i)}</li>" for i in r["ing"])
    pasos = "".join(f"<li>{E(p)}</li>" for p in r["pasos"])
    return f'''<article class="rec" id="{r['id']}">
<img src="../img/recetas/{r['img']}.webp" width="800" height="1000" loading="lazy" alt="{E(r['alt'])}">
<div class="rec-txt">
<p class="tag">{E(r['tag'])}</p>
<h3>{E(r['title'])}</h3>
<p class="intro">{E(r['intro'])}</p>
<p class="meta">{E(r['tiempo'])} · {r['porciones']} porciones</p>
<div class="truco"><p class="tag">El truco</p><p>{E(r['truco'])}</p></div>
<h4>Ingredientes</h4>
<ul>{ing}</ul>
<h4>Preparación</h4>
<ol>{pasos}</ol>
</div>
</article>'''

def grupo(g):
    return "\n".join(receta(r) for r in RECETAS if r["grupo"] == g)

chips = "".join(f'<a href="#{r["id"]}">{E(r["title"])}</a>' for r in RECETAS)

LOGO = '''<svg aria-hidden="true" viewBox="0 0 200 200" fill="none" style="width:40px;height:40px"><circle cx="100" cy="100" r="94" stroke="#F3EADB" stroke-width="6"></circle><path d="M142 52 C157 56 162 70 153 83 C133 114 98 142 52 156 C80 128 104 94 123 60 C127 52 135 49 142 52 Z" fill="#8E1F12"></path><path d="M148 56 C156 47 161 41 158 31" stroke="#F3EADB" stroke-width="8" stroke-linecap="round"></path><path d="M57 50 C80 58 124 100 152 158 C126 138 82 106 44 70 C41 59 47 49 57 50 Z" fill="#C4321C"></path><path d="M51 58 C43 49 39 42 43 32" stroke="#F3EADB" stroke-width="8" stroke-linecap="round"></path></svg>'''

TITLE = "Recetario Merkén & Paprika · Seis recetas con merkén chileno y paprika húngara"
DESC = "Pebre, papas al horno y provoleta con merkén del sur de Chile; gulyás, pollo a la paprika y körözött con paprika de Hungría. Recetas ilustradas, también en PDF."

page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<meta name="author" content="Manuel Torres Gere">
<meta name="theme-color" content="#0A0808">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article">
<meta property="og:url" content="{URL}">
<meta property="og:locale" content="es_AR">
<meta property="og:site_name" content="Merkén &amp; Paprika">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="{BASE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Courier+Prime:wght@700&family=DM+Sans:wght@400;500;700&family=Fraunces:ital,wght@0,900;1,900&display=swap">
<script type="application/ld+json">{schema()}</script>
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#F3E7D6;color:#1A1412;font:17px/1.6 'DM Sans',system-ui,sans-serif}}
a{{color:inherit}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
.top{{background:#0A0808;color:#F3EADB}}
.bar{{max-width:1200px;margin:0 auto;padding:24px 32px;display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:center}}
.brand{{display:flex;align-items:center;gap:12px;text-decoration:none;font:900 24px/1 'Fraunces',Georgia,serif;letter-spacing:-.01em}}
.brand i{{color:#E5492E}}
.btn{{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 22px;font-weight:700;font-size:16px;border-radius:8px;text-decoration:none;border:2px solid currentColor}}
.btn.red{{background:#C4321C;border-color:#C4321C;color:#F3EADB}}
.btn:hover{{background:#F3EADB;color:#14100E;border-color:#F3EADB}}
.btn.red:hover{{background:#A82815;border-color:#A82815;color:#F3EADB}}
.hero{{max-width:1200px;margin:0 auto;padding:48px 32px 72px;display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:56px;align-items:center}}
.tag{{margin:0;font:700 14px/1.3 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase;color:#C4321C}}
.top .tag{{color:#D9A25A}}
h1{{margin:12px 0 18px;font:900 clamp(36px,5vw,60px)/1.03 'Fraunces',Georgia,serif;letter-spacing:-.01em}}
h1 span{{color:#E5492E}}
.hero p.lead{{margin:0 0 28px;font-size:19px;max-width:560px}}
.hero .acts{{display:flex;flex-wrap:wrap;gap:12px}}
.hero img{{width:100%;height:auto;border-radius:8px;display:block}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;max-width:1200px;margin:0 auto;padding:28px 32px 0}}
.chips a{{font-size:15px;font-weight:500;text-decoration:none;border:1px solid #C9B595;border-radius:999px;padding:8px 14px;min-height:40px;display:inline-flex;align-items:center}}
.chips a:hover{{border-color:#C4321C;color:#C4321C}}
.reglas{{max-width:1200px;margin:0 auto;padding:48px 32px 8px}}
.reglas h2{{margin:8px 0 24px;font:900 clamp(26px,3.4vw,38px)/1.1 'Fraunces',Georgia,serif;max-width:760px}}
.reglas .g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px}}
.reglas .g div{{border-top:5px solid #1A1412;padding-top:12px}}
.reglas .g div:nth-child(1){{border-color:#D9A25A}}.reglas .g div:nth-child(2){{border-color:#C4321C}}
.reglas h3{{margin:0 0 6px;font:900 24px/1.2 'Fraunces',Georgia,serif}}
.reglas p{{margin:0}}
.parte{{max-width:1200px;margin:0 auto;padding:72px 32px 0}}
.parte>h2{{margin:8px 0 6px;font:900 clamp(32px,4.4vw,52px)/1.04 'Fraunces',Georgia,serif}}
.parte>p.sub{{margin:0 0 8px;font-size:19px;max-width:680px}}
.parte>p.sub a{{font-weight:700}}
.rec{{display:grid;grid-template-columns:320px minmax(0,1fr);gap:48px;align-items:start;padding:48px 0;border-bottom:1px solid #DCC9AE;scroll-margin-top:16px}}
.rec img{{width:100%;height:auto;border-radius:8px;display:block;position:sticky;top:24px}}
.rec h3{{margin:8px 0 10px;font:900 clamp(30px,3.6vw,44px)/1.05 'Fraunces',Georgia,serif}}
.rec .intro{{margin:0 0 10px;font-size:19px}}
.rec .meta{{margin:0 0 20px;font:700 15px 'Courier Prime','Courier New',monospace;letter-spacing:.06em;text-transform:uppercase;color:#6E5A45}}
.truco{{background:#1A1412;color:#F3EADB;border-radius:8px;padding:18px 22px;margin:0 0 24px}}
.truco .tag{{color:#D9A25A}}.truco p{{margin:4px 0 0}}
.rec h4{{margin:24px 0 8px;font:700 15px 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase;color:#C4321C}}
.rec ul,.rec ol{{margin:0;padding-left:1.3em}}
.rec li{{margin:6px 0}}
.rec li::marker{{color:#C4321C;font-weight:700}}
.pdf{{max-width:1200px;margin:0 auto;padding:72px 32px}}
.pdf div{{background:#0A0808;color:#F3EADB;border-radius:12px;padding:40px;display:flex;flex-wrap:wrap;gap:24px;justify-content:space-between;align-items:center}}
.pdf h2{{margin:0 0 6px;font:900 clamp(26px,3.2vw,36px)/1.1 'Fraunces',Georgia,serif}}
.pdf p{{margin:0;max-width:560px}}
.pdf .acts{{display:flex;flex-wrap:wrap;gap:12px}}
footer{{max-width:1200px;margin:0 auto;padding:0 32px 52px;display:flex;flex-wrap:wrap;gap:12px 20px;justify-content:space-between;font-size:15px;color:#6E5A45}}
footer a{{color:#1A1412;font-weight:700}}
a:focus-visible{{outline:3px solid #D9A25A;outline-offset:3px}}
@media (max-width:820px){{.hero{{grid-template-columns:1fr;gap:32px;padding:32px 20px 56px}}.hero img{{max-width:420px}}.rec{{grid-template-columns:1fr;gap:20px}}.rec img{{position:static;max-width:420px}}.bar,.chips,.reglas,.parte,.pdf,footer{{padding-left:20px;padding-right:20px}}.pdf div{{padding:28px}}}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
</style>
</head>
<body>
<div class="top">
<div class="bar">
<a class="brand" href="/">{LOGO}<span>Merkén <i>&amp;</i> Paprika</span></a>
<a class="btn" href="/#email">Anotarme</a>
</div>
<div class="hero">
<div>
<nav aria-label="Ruta"><p class="tag"><a href="/" style="text-decoration:none">Merkén &amp; Paprika</a> · Recetario</p></nav>
<h1>Seis recetas para <span>la misma cocina.</span></h1>
<p class="lead">Tres con merkén del sur de Chile y tres con paprika de la llanura húngara. Pebre, papas al horno, provoleta, gulyás, pollo a la paprika y körözött, con un truco en cada una.</p>
<div class="acts"><a class="btn red" href="#merken">Ver las recetas</a><a class="btn" href="../recetario-merken-y-paprika.pdf" target="_blank" rel="noopener">Descargar PDF<span aria-hidden="true">↗</span><span class="sr"> (se abre en otra pestaña)</span></a></div>
</div>
<img src="../img/ilus-misma-cocina.webp" width="760" height="944" alt="Ilustración: dos manos espolvorean merkén chileno y paprika húngara en la misma sartén de hierro" onerror="this.remove()">
</div>
</div>

<nav class="chips" aria-label="Recetas">{chips}</nav>

<section class="reglas" aria-labelledby="reglas">
<p class="tag">Antes de empezar</p>
<h2 id="reglas">Una regla para los dos: el condimento, al final o fuera del fuego.</h2>
<div class="g">
<div><h3>El merkén</h3><p>Ají cacho de cabra secado y ahumado, molido con semilla de cilantro y sal. Ya trae sal: probá antes de agregar más.</p></div>
<div><h3>La paprika</h3><p>Pimiento rojo secado y molido. Se quema en segundos con fuego fuerte y se vuelve amarga: sacá la olla del fuego antes de sumarla.</p></div>
<div><h3>Las medidas</h3><p>1 cdita = 1 cucharadita de té. 1 cda = 1 cucharada sopera. Las cantidades son un punto de partida: ajustá a tu gusto.</p></div>
</div>
</section>

<section class="parte" id="merken" aria-labelledby="h-merken">
<p class="tag">Parte 1 · Del sur de Chile</p>
<h2 id="h-merken">Recetas con merkén</h2>
<p class="sub">Ahumado a leña, tibio y con picor amable: el merkén es el condimento mapuche de La Araucanía. <a href="/#origen">Conocé su origen</a>.</p>
{grupo("merken")}
</section>

<section class="parte" id="paprika" aria-labelledby="h-paprika">
<p class="tag">Parte 2 · De la llanura húngara</p>
<h2 id="h-paprika">Recetas con paprika</h2>
<p class="sub">Dulce, frutada y de color profundo. En Hungría, de Szeged a Kalocsa, no es un toque: es la base del plato. <a href="/#origen">Conocé su origen</a>.</p>
{grupo("paprika")}
</section>

<section class="pdf" aria-labelledby="h-pdf">
<div>
<div><h2 id="h-pdf">El recetario ilustrado, en PDF</h2><p>Las seis recetas con sus ilustraciones, para tener en el celular mientras cocinás.</p></div>
<div class="acts"><a class="btn" href="../recetario-merken-y-paprika.pdf" target="_blank" rel="noopener">Descargar PDF<span aria-hidden="true">↗</span><span class="sr"> (se abre en otra pestaña)</span></a><a class="btn red" href="/#email">Quiero la primera tanda</a></div>
</div>
</section>

<footer>
<span>¿Cocinaste alguna? Contanos cómo te salió: <a href="mailto:hola@merkenypaprika.com">hola@merkenypaprika.com</a></span>
<span>© 2026 <a href="https://manueltorresgere.com/" target="_blank" rel="noopener">Manuel Torres Gere<span aria-hidden="true">↗</span><span class="sr"> (se abre en otra pestaña)</span></a> · Textos y diseño</span>
</footer>
</body>
</html>
'''

Path("recetario/index.html").write_text(page, encoding="utf-8")
print("ok", len(page))
