"""Genera una página propia para cada crónica, en castellano y en catalán:
  site/cronica/<id>.html      → /cronica/<id>
  site/ca/cronica/<id>.html   → /ca/cronica/<id>   (si existe data.ca.json)
Cada página lleva su foto, título y entradilla como vista previa (WhatsApp, redes, Google).
Ejecutar cada vez que cambie data.json:  python3 tools/make_cronicas.py site
Al pasar al dominio voleibolmundet.com, cambiar BASE y volver a ejecutar.
"""
import sys, os, json, html, glob
from datetime import date

SITE = sys.argv[1]
BASE = "https://web-mundet.netlify.app"

# Las páginas cargan la copia .webp de cada foto; og:image y Google siguen usando el .jpg original.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_webp
make_webp.run()
def webp(p):
    b, ext = os.path.splitext(p)
    return b + ".webp" if ext.lower() in (".jpg", ".jpeg", ".png") else p

L = {
 "es": dict(team={"SM": "Sénior masculino", "SF": "Sénior femenino", "SFA": "Sénior femenino A"},
            vs="vs", away="en casa de", mvp="MVP del partido", top="Máximos anotadores",
            good="Lo que funcionó", fix="Lo que hay que pulir", an="Conclusiones del informe del analista del partido.",
            ig="Crónica escrita a partir del post del club en Instagram.", share="Compartir", wa="Enviar por WhatsApp",
            copy="Copiar enlace", copied="Enlace copiado", more="Más crónicas", all="Todas las crónicas →", web="Ir a la web del club",
            vid={"Directo": "Ver el directo", "_": "Ver el partido"}, other="Llegir en català", poster="Ver el cartel en Instagram",
            legal="Aviso legal", priv="Privacidad",
            days=["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"],
            months=["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
            fmt=lambda d, D, M: f"{D[d.weekday()]} {d.day} de {M[d.month-1]} de {d.year}", prefix="", locale="es_ES"),
 "ca": dict(team={"SM": "Sènior masculí", "SF": "Sènior femení", "SFA": "Sènior femení A"},
            vs="vs", away="a casa de", mvp="MVP del partit", top="Màxims anotadors",
            good="El que va funcionar", fix="El que cal polir", an="Conclusions de l’informe de l’analista del partit.",
            ig="Crònica escrita a partir del post del club a Instagram.", share="Compartir", wa="Enviar per WhatsApp",
            copy="Copiar l’enllaç", copied="Enllaç copiat", more="Més cròniques", all="Totes les cròniques →", web="Anar al web del club",
            vid={"Directo": "Veure el directe", "Directe": "Veure el directe", "_": "Veure el partit"}, other="Leer en castellano", poster="Veure el cartell a Instagram",
            legal="Avís legal", priv="Privacitat",
            days=["dilluns", "dimarts", "dimecres", "dijous", "divendres", "dissabte", "diumenge"],
            months=["gener", "febrer", "març", "abril", "maig", "juny", "juliol", "agost", "setembre", "octubre", "novembre", "desembre"],
            fmt=lambda d, D, M: f"{D[d.weekday()]} {d.day} {('d’' if M[d.month-1][0] in 'aeiou' else 'de ')}{M[d.month-1]} de {d.year}", prefix="/ca", locale="ca_ES"),
}

e = lambda t: html.escape(str(t), quote=True)

CSS = """@font-face{font-family:'Archivo';font-weight:400 900;font-stretch:62% 125%;font-display:swap;src:url(/fonts/archivo-latin.woff2) format('woff2')}
:root{color-scheme:light dark;--navy:#0a1d45;--sun:#ffd21f;--hot:#ff5a36;--paper:light-dark(#fff,#0c1838);--paper2:light-dark(#f3f5fa,#0f1e45);--ink:light-dark(#0a1d45,#eef2ff);--soft:light-dark(#4a5878,#a9b5d6);--line:light-dark(#dfe4ef,#22336a)}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.7 Archivo,system-ui,sans-serif}
.top{background:var(--navy);color:#fff;padding:14px 0;position:sticky;top:0;z-index:5}.top .w{display:flex;align-items:center;justify-content:space-between;gap:12px}
.top a{color:#fff;text-decoration:none;font-weight:800;display:inline-flex;gap:10px;align-items:center;font-stretch:115%}.top img{width:38px;height:38px}
.top .lng{font-size:14px;font-weight:700;opacity:.85}
.w{max-width:820px;margin:0 auto;padding:0 22px}
.hero{position:relative;color:#fff;background:var(--navy);min-height:min(62vh,560px);display:flex;align-items:flex-end}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0a1d4500 20%,#0a1d45f2 92%)}
.hero .w{position:relative;z-index:2;padding-bottom:34px;width:100%}
.pill{display:inline-block;background:var(--sun);color:var(--navy);font-weight:800;font-size:13px;border-radius:99px;padding:5px 12px}
.score{display:flex;align-items:center;gap:18px;margin-top:14px;flex-wrap:wrap}.score b{font-size:clamp(54px,10vw,84px);font-weight:900;font-stretch:125%;line-height:1}.score b.w{color:var(--sun)}
.score span{font-weight:700;line-height:1.35}.sets{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}.sets span{background:#ffffff26;border-radius:8px;padding:3px 9px;font-size:14px;font-weight:700}
main{padding:40px 0 60px}h1{font-stretch:125%;font-weight:900;font-size:clamp(32px,5.5vw,50px);line-height:1.05;margin:0 0 16px}
.lead{font-size:21px;color:var(--ink);font-weight:600}p{color:var(--soft)}
.keys{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:26px 0}.keys div{background:var(--paper2);border-radius:16px;padding:14px 16px;font-size:14px;color:var(--soft);line-height:1.3}
.keys b{display:block;font-size:28px;font-weight:900;font-stretch:125%;color:var(--ink);margin-bottom:4px}.keys .mvp{background:var(--sun);color:var(--navy)}.keys .mvp b{font-size:20px;color:var(--navy)}
h2{font-stretch:115%;font-size:24px;margin:34px 0 12px}
.bars div{display:grid;grid-template-columns:150px 1fr 34px;gap:10px;align-items:center;font-size:15px;margin:6px 0}.bars i{height:10px;border-radius:9px;background:var(--hot);width:var(--w)}.bars b{text-align:right}
.an{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:20px}.an div{background:var(--paper2);border-radius:18px;padding:18px 20px}.an h3{margin:0 0 6px;font-size:17px}.an li{color:var(--soft);font-size:15.5px;margin:6px 0}
@media(max-width:640px){.an{grid-template-columns:1fr}.bars div{grid-template-columns:110px 1fr 30px}}
.note{font-size:14px}.btns{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--sun);color:var(--navy);text-decoration:none;padding:12px 20px;border-radius:99px;font-weight:800;font-size:15.5px;border:0;cursor:pointer;font-family:inherit}
.btn.o{background:var(--paper2);color:var(--ink)}.btn.wa{background:#25d366;color:#06301a}.btn.yt{background:#ff0033;color:#fff}
.share{border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:6px 0;margin-top:34px}.share .btns{margin:14px 0}
.more{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}.more a{display:block;background:var(--paper2);border-radius:18px;overflow:hidden;text-decoration:none;color:var(--ink)}
.more img{width:100%;aspect-ratio:16/10;object-fit:cover;display:block}.more span{display:block;padding:12px 14px;font-weight:800;line-height:1.25;font-size:15.5px}.more small{display:block;color:var(--soft);font-weight:600;font-size:13px;margin-top:4px}
a{color:var(--hot)}footer{border-top:1px solid var(--line);padding:22px 0;font-size:14px;color:var(--soft)}footer a{font-weight:700}"""


def ddate(c, lg):
    if c.get("fecha_txt"):
        t = c["fecha_txt"]
        return t[:1].upper() + t[1:]
    y, m, d = map(int, c["fecha"].split("-"))
    T = L[lg]
    s = T["fmt"](date(y, m, d), T["days"], T["months"])
    return s[:1].upper() + s[1:]


def page(c, D, lg, others):
    T = L[lg]
    url = f"{BASE}{T['prefix']}/cronica/{c['id']}"
    alt_lg = "ca" if lg == "es" else "es"
    alt_url = f"{L[alt_lg]['prefix']}/cronica/{c['id']}"
    w = c["marcador"][0] > c["marcador"][1]
    img = "/" + c["foto"].lstrip("/")
    team = T["team"].get(c.get("equipo", "SM"), "")
    home = f"{T['prefix']}/"
    m = next((x for x in D["calendario"] if x.get("cronica") == c["id"]), None)
    yt = "".join(f'<a class="btn yt" href="https://www.youtube.com/watch?v={e(v["id"])}" target="_blank" rel="noopener">{e(T["vid"].get(v.get("tipo"), T["vid"]["_"]))} · {e(v.get("dur", ""))}</a>' for v in (m or {}).get("yt") or [])
    post = None
    for j in (D.get("instagram") or {}).get("jornadas", []):
        for p in j["partidos"]:
            if p["id"] == c["id"]:
                post = j["post"]
    btns = yt + (f'<a class="btn o" href="{e(post)}" target="_blank" rel="noopener">{T["poster"]}</a>' if post else "")
    keys = "".join(f"<div><b>{e(v)}</b>{e(k)}</div>" for k, v in c.get("claves", []))
    if c.get("mvp"):
        keys += f'<div class="mvp"><b>{e(c["mvp"])}</b>{T["mvp"]}</div>'
    bars = ""
    if c.get("anotadores"):
        mx = c["anotadores"][0][1]
        bars = f'<h2>{T["top"]}</h2><div class="bars">' + "".join(f'<div><span>{e(n)}</span><i style="--w:{round(p/mx*100)}%"></i><b>{p}</b></div>' for n, p in c["anotadores"]) + "</div>"
    an = ""
    if c.get("analista"):
        a = c["analista"]
        an = (f'<div class="an"><div><h3>{T["good"]}</h3><ul>' + "".join(f"<li>{e(x)}</li>" for x in a["bien"]) +
              f'</ul></div><div><h3>{T["fix"]}</h3><ul>' + "".join(f"<li>{e(x)}</li>" for x in a["mejorar"]) +
              f'</ul></div></div><p class="note">{T["an"]}</p>')
    src = f'<p class="note">{T["ig"]}</p>' if c.get("fuente") == "instagram" else ""
    more = "".join(f'<a href="{T["prefix"]}/cronica/{o["id"]}"><img src="/{e(webp(o["foto"].lstrip("/")))}" alt="" loading="lazy"><span>{e(o["titulo"])}<small>{e(T["team"].get(o.get("equipo","SM"),""))} · {e(ddate(o, lg))}</small></span></a>' for o in others)
    title = f'{c["titulo"]} · CV Mundet'
    desc = c["entradilla"]
    ld = json.dumps({"@context": "https://schema.org", "@type": "NewsArticle", "headline": c["titulo"], "description": desc,
                     "image": [BASE + img], "datePublished": c["fecha"], "inLanguage": lg,
                     "publisher": {"@type": "SportsOrganization", "name": "Club Voleibol AA Llars Mundet", "logo": BASE + "/img/escudo.png"}},
                    ensure_ascii=False)
    shtxt = json.dumps(c["titulo"] + " · " + url, ensure_ascii=False)
    return f"""<!DOCTYPE html><html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<link rel="alternate" hreflang="{alt_lg}" href="{BASE}{alt_url}"><link rel="alternate" hreflang="{lg}" href="{url}">
<meta property="og:type" content="article"><meta property="og:site_name" content="CV Mundet"><meta property="og:locale" content="{T['locale']}">
<meta property="og:title" content="{e(c['titulo'])}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{e(img)}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="/favicon.png"><meta name="theme-color" content="#0a1d45">
<script type="application/ld+json">{ld}</script><style>{CSS}</style></head><body>
<div class="top"><div class="w"><a href="{home}"><img src="/img/escudo.webp" alt="">CV Mundet</a><a class="lng" href="{alt_url}" hreflang="{alt_lg}" lang="{alt_lg}">{T['other']}</a></div></div>
<div class="hero"><img src="{e(webp(img))}" alt=""><div class="w"><span class="pill">{e(team)} · {e(c['jornada'])}</span>
<div class="score"><b class="{'w' if w else ''}">{c['marcador'][0]}–{c['marcador'][1]}</b><span>{T['vs'] if c['local'] else T['away']} {e(c['rival'])}<br>{e(ddate(c, lg))}</span></div>
<div class="sets">{''.join(f'<span>{e(s)}</span>' for s in c.get('sets') or [])}</div></div></div>
<main><div class="w"><h1>{e(c['titulo'])}</h1><p class="lead">{e(desc)}</p>
<div class="keys">{keys}</div>{''.join(f'<p>{e(p)}</p>' for p in c['texto'])}{bars}{an}{src}
{f'<div class="btns">{btns}</div>' if btns else ''}
<div class="share"><div class="btns"><a class="btn wa" href="https://wa.me/?text={html.escape(__import__('urllib.parse').parse.quote(c['titulo'] + ' ' + url))}" target="_blank" rel="noopener">{T['wa']}</a><button class="btn o" type="button" id="cp">{T['copy']}</button></div></div>
<h2>{T['more']}</h2><div class="more">{more}</div>
<div class="btns"><a class="btn" href="{home}#cronicas">{T['all']}</a><a class="btn o" href="{home}">{T['web']}</a></div>
</div></main><footer><div class="w">© Club Voleibol AA Llars Mundet · <a href="/aviso-legal.html">{T['legal']}</a> · <a href="/privacidad.html">{T['priv']}</a></div></footer>
<script>document.getElementById('cp').onclick=e=>{{const b=e.currentTarget;(navigator.share?navigator.share({{title:{json.dumps(c['titulo'], ensure_ascii=False)},url:{json.dumps(url)}}}):navigator.clipboard.writeText({json.dumps(url)}).then(()=>{{b.textContent={json.dumps(T['copied'], ensure_ascii=False)}}})).catch(()=>{{}})}}</script>
</body></html>"""


langs = [("es", "data.json")]
if os.path.exists(os.path.join(SITE, "data.ca.json")):
    langs.append(("ca", "data.ca.json"))
urls = []
for lg, fn in langs:
    D = json.load(open(os.path.join(SITE, fn), encoding="utf-8"))
    out = os.path.join(SITE, L[lg]["prefix"].strip("/"), "cronica")
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(os.path.join(out, "*.html")):
        os.remove(f)
    cs = sorted(D["cronicas"], key=lambda c: c["fecha"], reverse=True)
    for c in cs:
        others = [o for o in cs if o["id"] != c["id"]][:3]
        open(os.path.join(out, c["id"] + ".html"), "w", encoding="utf-8").write(page(c, D, lg, others))
        urls.append(f"{BASE}{L[lg]['prefix']}/cronica/{c['id']}")
    print(lg, len(cs), "crónicas")

sm = os.path.join(SITE, "sitemap.xml")
s = open(sm, encoding="utf-8").read()
import re
s = re.sub(r"\s*<url><loc>[^<]*/cronica/[^<]*</loc>.*?</url>", "", s)
add = "".join(f"\n  <url><loc>{u}</loc><changefreq>monthly</changefreq><priority>0.6</priority></url>" for u in urls)
s = s.replace("\n</urlset>", add + "\n</urlset>")
open(sm, "w", encoding="utf-8").write(s)
print("sitemap", len(urls))
