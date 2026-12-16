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

CUR = ' aria-current="true"'

def mini(r):
    """Navegación de escritorio bajo la ilustración: las seis miniaturas y el enlace a la siguiente."""
    i = RECETAS.index(r)
    nxt = RECETAS[i+1] if i+1 < len(RECETAS) else None
    thumbs = "".join(
        f'<li><a href="#{o["id"]}" aria-label="{E(o["title"])}"{CUR if o is r else ""}>'
        f'<img src="../img/recetas/{o["img"]}.webp" width="800" height="1000" loading="lazy" alt=""></a></li>'
        for o in RECETAS)
    fin = (f'<a class="sigue-link" href="#{nxt["id"]}">Sigue: {E(nxt["title"])} <span aria-hidden="true">↓</span></a>' if nxt
           else f'<a class="back" href="#indice" data-from="{r["id"]}"><span aria-hidden="true">↑</span> Volver al índice</a>')
    return f'<nav class="rec-mini" aria-label="Las seis recetas"><ul>{thumbs}</ul>{fin}</nav>'

def receta(r):
    i = RECETAS.index(r)
    nxt = RECETAS[i+1] if i+1 < len(RECETAS) else None
    sigue = f'<a class="sigue-link" href="#{nxt["id"]}">Sigue: {E(nxt["title"])} <span aria-hidden="true">↓</span></a>' if nxt else ''
    ing = "".join(f"<li>{E(i)}</li>" for i in r["ing"])
    pasos = "".join(f"<li>{E(p)}</li>" for p in r["pasos"])
    return f'''<article class="rec" id="{r['id']}">
<div class="rec-fig">
<img src="../img/recetas/{r['img']}.webp" width="800" height="1000" loading="lazy" alt="{E(r['alt'])}">
{mini(r)}
</div>
<div class="rec-txt">
<p class="tag">{E(r['tag'])}</p>
<h3>{E(r['title'])}</h3>
<p class="intro">{E(r['intro'])}</p>
<p class="meta">{E(r['tiempo'])} · {r['porciones']} porciones</p>
<div class="truco"><p class="tag">El truco</p><p>{E(r['truco'])}</p></div>
<div class="cols">
<div><h4>Ingredientes</h4>
<ul>{ing}</ul></div>
<div><h4>Preparación</h4>
<ol>{pasos}</ol></div>
</div>
<div class="rec-nav"><a class="back" href="#indice" data-from="{r['id']}"><span aria-hidden="true">↑</span> Volver al índice</a>{sigue}</div>
</div>
</article>'''

def grupo(g):
    return "\n".join(receta(r) for r in RECETAS if r["grupo"] == g)

def card(r):
    n = RECETAS.index(r) + 1
    return (f'<li><a class="rk" href="#{r["id"]}" data-id="{r["id"]}"><span class="rk-fig"><img src="../img/recetas/{r["img"]}.webp" width="800" height="1000" alt="">'
            f'<span class="pill pill-visto" hidden>Recién vista</span><span class="pill pill-sigue" hidden>Sigue →</span></span>'
            f'<span class="k-tag">Receta {n:02d}</span><span class="k-t">{E(r["title"])}</span>'
            f'<span class="k-m">{E(r["tiempo"])}<span class="k-v" hidden> · ✓ Vista</span></span></a></li>')
ORIGEN = {
    "merken": ("origen-merken", "Con merkén", "Del sur de Chile", "Ahumado a leña, tibio y con picor amable."),
    "paprika": ("origen-paprika", "Con paprika", "De Hungría", "Dulce, frutada y de color profundo."),
}
def bloque(g):
    img, tag, tit, sub = ORIGEN[g]
    tile = (f'<li class="tile tile-{g}"><a href="#{g}"><img src="../img/{img}.webp" width="1050" height="700" alt="">'
            f'<span class="t-tag">{tag}</span><span class="t-t">{tit}</span><span class="t-s">{sub}</span></a></li>')
    return f'<ul class="bloque" aria-label="{tag}">' + tile + "".join(card(r) for r in RECETAS if r["grupo"] == g) + '</ul>'
cards = bloque("merken") + bloque("paprika")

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
html{{scroll-behavior:smooth}}
.rbar{{display:none}}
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
.indice{{max-width:1200px;margin:0 auto;padding:64px 32px 0;scroll-margin-top:8px}}
.indice h2{{margin:8px 0 24px;font:900 clamp(28px,3.6vw,42px)/1.08 'Fraunces',Georgia,serif}}
.indice h2{{margin-bottom:6px}}
.i-sub{{margin:0 0 28px;font-size:19px}}
.bloque{{list-style:none;margin:0 0 32px;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}}
.indice a{{display:block;text-decoration:none;border-radius:10px}}
.rk-fig{{position:relative;display:block;margin-bottom:12px}}
.rk-fig img{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:8px;display:block;transition:transform .25s ease}}
.rk:hover .rk-fig img{{transform:translateY(-4px)}}
.rk-fig::after{{content:"";position:absolute;inset:-14px;border:3px solid #C4321C;border-radius:14px;opacity:0;pointer-events:none;transition:inset .3s ease-out,opacity .3s ease-out}}
.rk.visto .rk-fig::after{{inset:-6px;opacity:1}}
.pill{{position:absolute;top:10px;left:10px;font:700 12px/1 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase;padding:8px 12px;border-radius:999px;color:#F3EADB;opacity:0;transform:translateY(8px);transition:opacity .2s ease-out,transform .2s ease-out}}
.pill-visto{{background:#C4321C;transform:none;transition:opacity .4s ease}}
.pill-sigue{{background:#1A1412}}
.pill.on{{opacity:1;transform:none}}
.k-tag{{display:block;font:700 13px/1.3 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase;color:#C4321C}}
.k-t{{display:block;margin:4px 0 2px;font:900 22px/1.15 'Fraunces',Georgia,serif}}
.rk:hover .k-t{{color:#C4321C}}
.k-m{{display:block;font-size:15px;color:#6E5A45}}
.k-v{{color:#C4321C;font-weight:700}}
.tile a{{height:100%;border-radius:8px;overflow:hidden;padding-bottom:20px}}
.tile img{{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;display:block;margin-bottom:16px}}
.tile-merken a{{background:#D9A25A;color:#1A1412}}.tile-paprika a{{background:#C4321C;color:#F3EADB}}
.t-tag{{display:block;padding:0 16px;font:700 13px/1.3 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase}}
.t-t{{display:block;padding:4px 16px 6px;font:900 26px/1.08 'Fraunces',Georgia,serif}}
.t-s{{display:block;padding:0 16px;font-size:15px;line-height:1.4}}
.rec-nav{{display:flex;flex-wrap:wrap;gap:8px 28px;align-items:center;margin-top:20px}}
.rec-nav .back{{margin-top:0}}
@media (min-width:821px){{.rec-nav .sigue-link{{display:none}}}}
.sigue-link{{display:inline-flex;align-items:center;gap:6px;min-height:44px;font-size:15px;font-weight:700;text-decoration:none;color:#1A1412}}
.sigue-link:hover{{color:#C4321C}}
.reglas{{max-width:1200px;margin:0 auto;padding:48px 32px 8px}}
.reglas h2{{margin:8px 0 24px;font:900 clamp(26px,3.4vw,38px)/1.1 'Fraunces',Georgia,serif;max-width:760px}}
.reglas .g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px}}
.reglas .g div{{border-top:5px solid #1A1412;padding-top:12px}}
.reglas .g div:nth-child(1){{border-color:#D9A25A}}.reglas .g div:nth-child(2){{border-color:#C4321C}}
.reglas h3{{margin:0 0 6px;font:900 24px/1.2 'Fraunces',Georgia,serif}}
.reglas p{{margin:0}}
.parte{{max-width:1200px;margin:0 auto;padding:72px 32px 0}}
.p-head{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:48px;align-items:center;padding-bottom:16px}}
.p-head img{{width:100%;height:auto;border-radius:8px;display:block}}
.p-head h2{{margin:8px 0 10px;font:900 clamp(32px,4.4vw,52px)/1.04 'Fraunces',Georgia,serif}}
.p-head p.sub{{margin:0;font-size:19px;max-width:520px}}
.p-head p.sub a{{font-weight:700}}
.rec{{display:grid;grid-template-columns:320px minmax(0,1fr);gap:48px;align-items:start;padding:48px 0;border-bottom:1px solid #DCC9AE;scroll-margin-top:16px}}
.rec-fig{{position:sticky;top:24px}}
.rec-fig>img{{width:auto;max-width:100%;height:auto;max-height:calc(100vh - 290px);border-radius:8px;display:block}}
.rec-mini{{margin-top:16px}}
.rec .rec-mini ul{{list-style:none;margin:0 0 4px;padding:0;display:grid;grid-template-columns:repeat(3,56px);gap:8px}}
.rec .rec-mini li{{margin:0}}
.rec-mini li a{{display:block;border-radius:6px}}
.rec-mini li img{{width:56px;height:70px;object-fit:cover;border-radius:6px;display:block;border:2px solid transparent;transition:border-color .15s}}
.rec-mini li a:hover img{{border-color:#D9A25A}}
.rec-mini li a[aria-current] img{{border-color:#C4321C}}
.rec-mini .back{{margin-top:0}}
.rec h3{{margin:8px 0 10px;font:900 clamp(30px,3.6vw,44px)/1.05 'Fraunces',Georgia,serif}}
.rec .intro{{margin:0 0 10px;font-size:19px}}
.rec .meta{{margin:0 0 20px;font:700 15px 'Courier Prime','Courier New',monospace;letter-spacing:.06em;text-transform:uppercase;color:#6E5A45}}
.truco{{background:#EFDCC0;border-left:4px solid #D9A25A;border-radius:0 8px 8px 0;padding:14px 20px;margin:0 0 8px}}
.truco .tag{{color:#9A6420}}.truco p{{margin:4px 0 0}}
.cols{{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:40px}}
.back{{display:inline-flex;align-items:center;gap:6px;min-height:44px;margin-top:20px;font-size:15px;font-weight:700;color:#6E5A45;text-decoration:none}}
.back:hover{{color:#C4321C}}
.rec h4{{margin:24px 0 8px;font:700 15px 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase;color:#C4321C}}
.rec ul,.rec ol{{margin:0;padding-left:1.3em}}
.rec li{{margin:6px 0}}
.rec li::marker{{color:#C4321C;font-weight:700}}
.pdf{{max-width:1200px;margin:0 auto;padding:72px 32px}}
.pdf-box{{background:#0A0808;color:#F3EADB;border-radius:12px;padding:40px 48px;display:grid;grid-template-columns:180px minmax(0,1fr);gap:48px;align-items:center}}
.pdf-box img{{width:100%;height:auto;border-radius:6px;display:block;box-shadow:0 12px 32px rgba(0,0,0,.45);transform:rotate(-2deg)}}
.pdf-box .tag{{color:#D9A25A;margin-bottom:8px}}
.pdf-box .acts{{margin-top:24px}}
.pdf h2{{margin:0 0 6px;font:900 clamp(26px,3.2vw,36px)/1.1 'Fraunces',Georgia,serif}}
.pdf-box p{{margin:0;max-width:560px}}
.pdf .acts{{display:flex;flex-wrap:wrap;gap:12px}}
footer{{max-width:1200px;margin:0 auto;padding:0 32px 52px;display:flex;flex-wrap:wrap;gap:12px 20px;justify-content:space-between;font-size:15px;color:#6E5A45}}
footer a{{color:#1A1412;font-weight:700}}
a:focus-visible{{outline:3px solid #D9A25A;outline-offset:3px}}
@media (max-width:1000px){{.cols{{grid-template-columns:1fr;gap:0}}}}
@media (max-width:820px){{.hero{{grid-template-columns:1fr;gap:32px;padding:32px 20px 56px}}.hero img{{max-width:420px}}.rec{{grid-template-columns:1fr;gap:20px}}.rec-fig{{position:static}}.rec-fig>img{{width:100%;max-width:420px;max-height:none}}.rec-mini{{display:none}}.bar,.indice,.reglas,.parte,.pdf,footer{{padding-left:20px;padding-right:20px}}
.bar{{flex-wrap:nowrap;padding-top:16px;padding-bottom:16px}}.brand{{font-size:20px;gap:10px}}.brand svg{{width:32px!important;height:32px!important}}.bar .btn{{min-height:44px;padding:0 16px;font-size:15px}}
.bloque{{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 12px;margin-bottom:24px}}.k-t{{font-size:18px;line-height:1.17}}.k-m{{font-size:14px}}.t-t{{font-size:22px;padding:4px 14px 6px}}.t-tag,.t-s{{padding:0 14px}}.t-s{{font-size:14px}}.pill{{top:8px;left:8px;font-size:11px;padding:7px 10px}}
.p-head{{grid-template-columns:1fr;gap:24px}}.pdf-box{{grid-template-columns:1fr;padding:28px;gap:28px}}.pdf-box img{{max-width:150px}}}}
@media (max-width:1000px) and (min-width:821px){{.bloque{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media (max-width:820px){{
.rbar{{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:20;align-items:center;gap:12px;background:#0A0808;color:#F3EADB;padding:12px 16px calc(12px + env(safe-area-inset-bottom));transform:translateY(110%);visibility:hidden;transition:transform .22s ease-out,visibility 0s linear .22s}}
.rbar.on{{transform:none;visibility:visible;transition:transform .22s ease-out}}
.rbar>img{{width:42px;height:52px;object-fit:cover;border-radius:4px;flex:none;transition:opacity .18s}}
.rb-next{{gap:6px;padding:0 10px 0 4px}}
.rb-next-img{{width:32px;height:40px;object-fit:cover;border-radius:4px;display:block}}
.rb-txt{{flex:1;min-width:0;transition:opacity .18s}}
.rbar.fade>img,.rbar.fade .rb-txt{{opacity:0}}
.rb-num{{display:block;font:700 12px/1.3 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase;color:#D9A25A}}
.rb-name{{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-weight:700;font-size:15px;line-height:1.2}}
.rb-btn{{flex:none;display:inline-flex;align-items:center;gap:4px;min-height:44px;padding:0 14px;border-radius:8px;font-weight:700;font-size:15px;text-decoration:none;border:2px solid #F3EADB;color:#F3EADB}}
.rb-next{{background:#C4321C;border-color:#C4321C}}
.rb-btn[hidden]{{display:none}}
.rb-btn:focus-visible{{outline:3px solid #D9A25A;outline-offset:2px}}
}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}.rbar,.rbar.on,.rbar>img,.rb-txt{{transition:none!important}}.rk-fig img,.rk-fig::after,.pill{{transition:none!important}}.rk:hover .rk-fig img{{transform:none}}}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
/* Modo cocina (solo móvil) */
.rb-cocina,.desmarcar{{display:none}}
@media (max-width:820px){{
.rbar{{gap:8px;padding-left:12px;padding-right:12px}}
.rbar .rb-idx{{width:44px;height:44px;padding:0;justify-content:center;color:#F3EADB}}
.rbar .rb-next{{padding:0 8px 0 4px}}
.rb-cocina{{flex:none;display:inline-flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;min-width:52px;min-height:44px;padding:2px 6px;border-radius:8px;border:2px solid #D9A25A;background:transparent;color:#D9A25A;font:700 11px/1 'DM Sans',system-ui,sans-serif;cursor:pointer}}
.rb-cocina[aria-pressed="true"]{{background:#D9A25A;color:#1A1412}}
.rb-cocina:focus-visible{{outline:3px solid #F3EADB;outline-offset:2px}}
.rb-aviso{{position:fixed;left:16px;right:16px;bottom:calc(84px + env(safe-area-inset-bottom));z-index:21;margin:0;padding:12px 16px;border-radius:8px;background:#1A1412;color:#F3EADB;font-size:15px;line-height:1.4;box-shadow:0 8px 24px rgba(0,0,0,.3)}}
body.cocina .rec ol li{{font-size:20px;line-height:1.5}}
body.cocina .rec ul{{list-style:none;padding-left:0}}
body.cocina .rec li{{margin:2px 0}}
.ck{{display:flex;align-items:flex-start;gap:12px;min-height:44px;padding:8px 0;cursor:pointer;-webkit-tap-highlight-color:transparent}}
.ck input{{flex:none;width:22px;height:22px;margin:2px 0 0;accent-color:#C4321C;cursor:pointer}}
body.cocina .rec ol .ck input{{margin-top:4px}}
.ck input:focus-visible{{outline:3px solid #D9A25A;outline-offset:2px}}
body.cocina .rec li.hecho{{color:#6E5A45;text-decoration:line-through;text-decoration-thickness:2px;text-decoration-color:#C4321C;transition:color .2s}}
.ing-det summary{{list-style:none;display:flex;align-items:center;gap:8px;min-height:44px;margin:16px 0 0;font:700 15px 'Courier Prime','Courier New',monospace;letter-spacing:.08em;text-transform:uppercase;color:#C4321C;cursor:pointer}}
.ing-det summary::-webkit-details-marker{{display:none}}
.ing-det summary::after{{content:"▾";font-size:18px;transition:transform .2s}}
.ing-det:not([open]) summary::after{{transform:rotate(-90deg)}}
.ing-det summary:focus-visible{{outline:3px solid #D9A25A;outline-offset:2px}}
body.cocina .desmarcar{{display:inline-flex;align-items:center;min-height:44px;margin-top:8px;padding:0;border:0;background:none;font:700 15px 'DM Sans',system-ui,sans-serif;color:#C4321C;text-decoration:underline;cursor:pointer}}
.desmarcar:focus-visible{{outline:3px solid #D9A25A;outline-offset:2px}}
body.cocina .desmarcar[hidden]{{display:none}}
}}
@media (max-width:400px){{.rb-num{{display:none}}}}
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
<div class="acts"><a class="btn red" href="#indice">Ver las recetas</a><a class="btn" href="../recetario-merken-y-paprika.pdf" target="_blank" rel="noopener">Descargar PDF<span aria-hidden="true">↗</span><span class="sr"> (se abre en otra pestaña)</span></a></div>
</div>
<img src="../img/ilus-misma-cocina.webp" width="760" height="944" alt="Ilustración: dos manos espolvorean merkén chileno y paprika húngara en la misma sartén de hierro" onerror="this.remove()">
</div>
</div>

<nav class="indice" id="indice" aria-labelledby="h-indice">
<p class="tag">Índice</p>
<h2 id="h-indice">Elegí por dónde empezar</h2>
<p class="i-sub">Tres recetas con merkén de Chile y tres con paprika de Hungría.</p>
{cards}
</nav>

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
<header class="p-head"><div>
<p class="tag">Parte 1 · Del sur de Chile</p>
<h2 id="h-merken">Recetas con merkén</h2>
<p class="sub">Ahumado a leña, tibio y con picor amable: el merkén es el condimento mapuche de La Araucanía. <a href="/#origen">Conocé su origen</a>.</p>
</div><img src="../img/origen-merken.webp" width="1050" height="700" loading="lazy" alt="Ilustración: volcán nevado de La Araucanía y ajíes cacho de cabra secándose al sol"></header>
{grupo("merken")}
</section>

<section class="parte" id="paprika" aria-labelledby="h-paprika">
<header class="p-head"><div>
<p class="tag">Parte 2 · De la llanura húngara</p>
<h2 id="h-paprika">Recetas con paprika</h2>
<p class="sub">Dulce, frutada y de color profundo. En Hungría, de Szeged a Kalocsa, no es un toque: es la base del plato. <a href="/#origen">Conocé su origen</a>.</p>
</div><img src="../img/origen-paprika.webp" width="1050" height="700" loading="lazy" alt="Ilustración: casa de campo húngara con ristras de paprika, pozo de balancín y campos rojos al atardecer"></header>
{grupo("paprika")}
</section>

<section class="pdf" aria-labelledby="h-pdf">
<div class="pdf-box">
<img src="../img/recetario-portada.webp" width="400" height="738" loading="lazy" alt="Portada del recetario en PDF: dos manos espolvorean merkén y paprika en una sartén">
<div><p class="tag">Para el celular</p><h2 id="h-pdf">El recetario ilustrado, en PDF</h2><p>Las seis recetas con sus ilustraciones, en formato vertical para tener a mano mientras cocinás. 12 páginas · 4,6 MB.</p>
<div class="acts"><a class="btn" href="../recetario-merken-y-paprika.pdf" target="_blank" rel="noopener">Descargar PDF<span aria-hidden="true">↗</span><span class="sr"> (se abre en otra pestaña)</span></a><a class="btn red" href="/#email">Quiero la primera tanda</a></div>
</div>
</div>
</section>

<footer>
<span>¿Cocinaste alguna? Contanos cómo te salió: <a href="mailto:hola@merkenypaprika.com">hola@merkenypaprika.com</a></span>
<span>© 2026 <a href="https://manueltorresgere.com/" target="_blank" rel="noopener">Manuel Torres Gere<span aria-hidden="true">↗</span><span class="sr"> (se abre en otra pestaña)</span></a> · Textos y diseño</span>
</footer>
<nav class="rbar" id="rbar" aria-label="Receta actual" aria-hidden="true">
<img src="" width="800" height="1000" alt="">
<div class="rb-txt"><span class="rb-num"></span><span class="rb-name"></span></div>
<button type="button" class="rb-cocina" aria-pressed="false" aria-label="Modo cocina"><svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11h16v3a6 6 0 0 1-6 6h-4a6 6 0 0 1-6-6z"/><path d="M2 11h2M20 11h2"/><path d="M9 7c0-1.5 1-1.5 1-3M14 7c0-1.5 1-1.5 1-3"/></svg><span>Cocina</span></button>
<a class="rb-btn rb-idx" href="#indice" aria-label="Volver al índice"><svg aria-hidden="true" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="4" y="4" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1"/></svg></a>
<a class="rb-btn rb-next" href="#"><img class="rb-next-img" src="" width="800" height="1000" alt=""><span aria-hidden="true">↓</span></a>
</nav>
<p class="rb-aviso" role="status" hidden></p>
<script>
(function(){{
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var KEY = 'mp-vistas', vistas = [];
  try {{ vistas = JSON.parse(sessionStorage.getItem(KEY) || '[]'); }} catch(e) {{}}
  var cards = Array.prototype.slice.call(document.querySelectorAll('.rk'));
  function card(id){{ return document.querySelector('.rk[data-id="' + id + '"]'); }}
  function marcarVista(c){{ var v = c.querySelector('.k-v'); if (v) v.hidden = false; }}
  vistas.forEach(function(id){{ var c = card(id); if (c) marcarVista(c); }});
  function guardar(id){{ if (vistas.indexOf(id) < 0) vistas.push(id); try {{ sessionStorage.setItem(KEY, JSON.stringify(vistas)); }} catch(e) {{}} }}
  function onScrollEnd(fn){{
    if (reduce) {{ fn(); return; }}
    var done = false, t;
    function go(){{ if (done) return; done = true; window.removeEventListener('scrollend', go); clearTimeout(t); fn(); }}
    if ('onscrollend' in window) window.addEventListener('scrollend', go, {{once: true}});
    t = setTimeout(go, 900);
  }}
  function limpiar(){{
    cards.forEach(function(c){{ c.classList.remove('visto'); c.querySelectorAll('.pill').forEach(function(p){{ p.classList.remove('on'); p.hidden = true; }}); }});
  }}
  function mostrar(p, delay){{ p.hidden = false; setTimeout(function(){{ p.classList.add('on'); }}, reduce ? 0 : delay); }}
  function volver(id, ev){{
      var c = card(id);
      if (!c) return;
      if (ev) ev.preventDefault();
      limpiar(); guardar(id);
      var i = cards.indexOf(c), next = cards[i + 1];
      var top = c.getBoundingClientRect().top + window.scrollY - window.innerHeight * 0.28;
      window.scrollTo({{top: Math.max(0, top), behavior: reduce ? 'auto' : 'smooth'}});
      history.replaceState(null, '', '#indice');
      onScrollEnd(function(){{
        c.classList.add('visto');
        var pv = c.querySelector('.pill-visto'); mostrar(pv, 0);
        if (next) mostrar(next.querySelector('.pill-sigue'), 150);
        setTimeout(function(){{ pv.classList.remove('on'); marcarVista(c); setTimeout(function(){{ pv.hidden = true; }}, reduce ? 0 : 400); }}, 2000);
        c.focus({{preventScroll: true}});
      }});
  }}
  document.querySelectorAll('.back[data-from]').forEach(function(a){{
    a.addEventListener('click', function(ev){{ volver(a.getAttribute('data-from'), ev); }});
  }});
  cards.forEach(function(c){{ c.addEventListener('click', limpiar); }});

  // Barra de receta (solo móvil)
  var bar = document.getElementById('rbar');
  var mq = window.matchMedia('(max-width: 820px)');
  var recs = Array.prototype.slice.call(document.querySelectorAll('.rec'));
  var pdf = document.querySelector('.pdf');
  var bImg = bar.querySelector(':scope > img'), bNextImg = bar.querySelector('.rb-next-img'), bNum = bar.querySelector('.rb-num'), bName = bar.querySelector('.rb-name');
  var bIdx = bar.querySelector('.rb-idx'), bNext = bar.querySelector('.rb-next');
  var actual = null, ticking = false, activa = false;
  function pintar(r){{
    var i = recs.indexOf(r), next = recs[i + 1];
    var c = card(r.id);
    bImg.src = c.querySelector('img').getAttribute('src');
    bNum.textContent = 'Receta ' + String(i + 1).padStart(2, '0');
    bName.textContent = r.querySelector('h3').textContent;
    if (next) {{ bNext.hidden = false; bNext.href = '#' + next.id; bNextImg.src = card(next.id).querySelector('img').getAttribute('src'); bNext.setAttribute('aria-label', 'Siguiente receta: ' + next.querySelector('h3').textContent); }}
    else bNext.hidden = true;
  }}
  function cambiar(r){{
    if (r === actual) return;
    var primera = !actual; actual = r;
    if (reduce || primera || !bar.classList.contains('on')) {{ pintar(r); return; }}
    bar.classList.add('fade');
    setTimeout(function(){{ pintar(r); bar.classList.remove('fade'); }}, 180);
  }}
  function revisar(){{
    ticking = false;
    if (!mq.matches) {{ bar.classList.remove('on'); return; }}
    var mid = window.innerHeight / 2, cur = null;
    recs.forEach(function(r){{ if (r.getBoundingClientRect().top < mid) cur = r; }});
    var antesPdf = pdf.getBoundingClientRect().top > window.innerHeight * 0.85;
    if (!cur || !antesPdf) activa = false;
    else if (!activa && (document.body.classList.contains('cocina') || cur.querySelector('h3').getBoundingClientRect().bottom < 0)) activa = true;
    var ver = activa;
    if (cur) cambiar(cur);
    bar.classList.toggle('on', ver);
    bar.setAttribute('aria-hidden', ver ? 'false' : 'true');
  }}
  function pedir(){{ if (!ticking) {{ ticking = true; requestAnimationFrame(revisar); }} }}
  window.addEventListener('scroll', pedir, {{passive: true}});
  window.addEventListener('resize', pedir);
  bIdx.addEventListener('click', function(ev){{ if (actual) volver(actual.id, ev); }});
  revisar();

  // Modo cocina (solo móvil): pantalla encendida, pasos grandes, ingredientes y pasos para tachar
  var bCocina = bar.querySelector('.rb-cocina'), aviso = document.querySelector('.rb-aviso');
  var cocina = false, lock = null, tAviso;
  function clave(r){{ return 'mp-cocina-' + r.id; }}
  function items(r){{ return Array.prototype.slice.call(r.querySelectorAll('.cols li')); }}
  function idItem(r, li){{ var ol = li.parentNode.tagName === 'OL'; return (ol ? 'p' : 'i') + Array.prototype.indexOf.call(li.parentNode.children, li); }}
  function leer(r){{ try {{ return JSON.parse(localStorage.getItem(clave(r)) || '[]'); }} catch(e) {{ return []; }} }}
  function escribir(r){{
    var h = items(r).filter(function(li){{ return li.classList.contains('hecho'); }}).map(function(li){{ return idItem(r, li); }});
    try {{ if (h.length) localStorage.setItem(clave(r), JSON.stringify(h)); else localStorage.removeItem(clave(r)); }} catch(e) {{}}
    botonDesmarcar(r, h.length > 0);
  }}
  function botonDesmarcar(r, ver){{
    var b = r.querySelector('.desmarcar');
    if (!b && ver) {{
      b = document.createElement('button'); b.type = 'button'; b.className = 'desmarcar'; b.textContent = 'Desmarcar todo';
      b.addEventListener('click', function(){{
        items(r).forEach(function(li){{ li.classList.remove('hecho'); var i = li.querySelector('input'); if (i) i.checked = false; }});
        escribir(r);
        var p = r.querySelector('.cols'); p.setAttribute('tabindex', '-1'); p.focus({{preventScroll: true}});
      }});
      r.querySelector('.cols').after(b);
    }}
    if (b) b.hidden = !ver;
  }}
  recs.forEach(function(r){{
    var h = leer(r);
    items(r).forEach(function(li){{ if (h.indexOf(idItem(r, li)) >= 0) li.classList.add('hecho'); }});
    if (h.length) botonDesmarcar(r, true);
  }});
  function armar(r){{
    items(r).forEach(function(li){{
      if (li.querySelector('.ck')) return;
      var lab = document.createElement('label'), inp = document.createElement('input'), sp = document.createElement('span');
      lab.className = 'ck'; inp.type = 'checkbox'; inp.checked = li.classList.contains('hecho');
      while (li.firstChild) sp.appendChild(li.firstChild);
      lab.appendChild(inp); lab.appendChild(sp); li.appendChild(lab);
      inp.addEventListener('change', function(){{ li.classList.toggle('hecho', inp.checked); escribir(r); }});
    }});
    var ul = r.querySelector('.cols ul'), h4 = ul && ul.previousElementSibling;
    if (ul && h4 && h4.tagName === 'H4') {{
      var d = document.createElement('details'), s = document.createElement('summary');
      d.className = 'ing-det'; d.open = true; s.textContent = h4.textContent;
      d.appendChild(s); ul.parentNode.insertBefore(d, ul); d.appendChild(ul); h4.hidden = true;
    }}
  }}
  function desarmar(r){{
    items(r).forEach(function(li){{
      var lab = li.querySelector('.ck'); if (!lab) return;
      var sp = lab.querySelector('span'); while (sp.firstChild) li.appendChild(sp.firstChild); lab.remove();
    }});
    var d = r.querySelector('.ing-det');
    if (d) {{ var ul = d.querySelector('ul'), h4 = d.previousElementSibling; d.parentNode.insertBefore(ul, d); d.remove(); if (h4) h4.hidden = false; }}
  }}
  function avisar(t){{
    aviso.textContent = t; aviso.hidden = false; clearTimeout(tAviso);
    tAviso = setTimeout(function(){{ aviso.hidden = true; }}, 4000);
  }}
  function pedirLock(){{
    if (!('wakeLock' in navigator)) return Promise.reject(new Error('sin soporte'));
    return navigator.wakeLock.request('screen').then(function(l){{ lock = l; l.addEventListener('release', function(){{ if (lock === l) lock = null; }}); }});
  }}
  function soltarLock(){{ if (lock) {{ var l = lock; lock = null; l.release().catch(function(){{}}); }} }}
  function entrar(){{
    cocina = true; document.body.classList.add('cocina'); bCocina.setAttribute('aria-pressed', 'true');
    recs.forEach(armar);
    pedirLock().catch(function(){{ avisar('Tu navegador no mantiene la pantalla encendida.'); }});
    pedir();
  }}
  function salir(){{
    cocina = false; document.body.classList.remove('cocina'); bCocina.setAttribute('aria-pressed', 'false');
    recs.forEach(desarmar); soltarLock(); aviso.hidden = true; pedir();
  }}
  bCocina.addEventListener('click', function(){{ if (cocina) salir(); else entrar(); }});
  document.addEventListener('visibilitychange', function(){{
    if (!cocina) return;
    if (document.visibilityState === 'visible') {{ if (!lock) pedirLock().catch(function(){{}}); }}
    else soltarLock();
  }});
  mq.addEventListener('change', function(){{ if (!mq.matches && cocina) salir(); }});
}})();
</script>
</body>
</html>
'''

Path("recetario/index.html").write_text(page, encoding="utf-8")
print("ok", len(page))
