"""Convierte el prototipo (artifact) en la versión final para Netlify. Se aplica una sola vez a site/index.html."""
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b, 1)

SITE = "https://www.voleibolmundet.com/"
DESC = ("Club Voleibol AA Llars Mundet, Barcelona, desde 1962. Crónicas y resultados del sénior masculino de Primera "
        "Nacional y del sénior femenino, toda la cantera cada fin de semana, directos en YouTube y patrocinio.")

# ---------- <head> ----------
rep("<title>CV Mundet – rediseño web</title>", "<title>CV Mundet · Club Voleibol AA Llars Mundet</title>")
s = re.sub(r'<meta name="claude:search" content="[^"]*">\n', "", s, count=1)
rep("""<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap" rel="stylesheet">
""", f"""<meta name="description" content="{DESC}">
<link rel="canonical" href="{SITE}">
<meta name="theme-color" content="#0a1d45">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="CV Mundet">
<meta property="og:title" content="CV Mundet · Esto es Mundet">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"SportsOrganization","name":"Club Voleibol AA Llars Mundet","alternateName":"CV Mundet","sport":"Volleyball","foundingDate":"1962","url":"{SITE}","logo":"{SITE}img/escudo.png","email":"voleibolmundet@gmail.com","location":{{"@type":"Place","name":"Poliesportiu Municipal El Carmel","address":{{"@type":"PostalAddress","streetAddress":"Carrer de les Ciències, 43","postalCode":"08032","addressLocality":"Barcelona","addressCountry":"ES"}}}},"sameAs":["https://www.instagram.com/voleibolmundet/","https://www.youtube.com/@CVMundet","https://www.facebook.com/clubvoleibolmundet","https://www.tiktok.com/@voleibolmundet"]}}</script>
""")

FONTS = """@font-face{font-family:'Archivo';font-style:normal;font-weight:400 900;font-stretch:62% 125%;font-display:swap;src:url(fonts/archivo-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:'Archivo';font-style:normal;font-weight:400 900;font-stretch:62% 125%;font-display:swap;src:url(fonts/archivo-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
"""
rep("<style>\n", "<style>\n" + FONTS)

# ---------- CSS nuevo ----------
CSS = """
/* ===== Reproductor de YouTube ===== */
dialog#ytDlg{border:0;padding:0;border-radius:22px;width:min(1100px,calc(100% - 24px));background:#000;color:#fff;box-shadow:0 40px 80px #000a;overflow:hidden}
dialog#ytDlg::backdrop{background:#071533e6;backdrop-filter:blur(6px)}
#ytFrame{position:relative;aspect-ratio:16/9;background:#000}
#ytFrame iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.ytBar{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:space-between;padding:12px 18px;background:#0b0b0b;font-size:14px}
.ytBar b{font-weight:750}
.ytBar a{color:#fff;font-weight:750}
#ytDlg .x{top:10px;right:10px}
/* ===== Pie legal ===== */
.legal{border-top:1px solid #ffffff1a;margin-top:28px;padding-top:18px;display:flex;flex-wrap:wrap;gap:8px 22px;font-size:13.5px;opacity:.85}
.legal a{color:#c7d1ee}
/* ===== Formulario ===== */
.hp{position:absolute!important;left:-9999px!important;width:1px;height:1px;overflow:hidden}
.consent{display:flex;gap:10px;align-items:flex-start;font-size:13.5px;line-height:1.4}
.consent input{width:18px;height:18px;margin-top:1px;flex:none;accent-color:var(--navy)}
.consent a{font-weight:700}
"""
i = s.rfind("</style>")
s = s[:i] + CSS + s[i:]

# ---------- Formulario: Netlify Forms ----------
rep('<form id="f" class="rv" novalidate>',
    '<form id="f" class="rv" name="patrocinio" method="POST" action="/" data-netlify="true" netlify-honeypot="empresa_web" novalidate>\n'
    '      <input type="hidden" name="form-name" value="patrocinio">\n'
    '      <p class="hp"><label>No rellenar: <input name="empresa_web" tabindex="-1" autocomplete="off"></label></p>')
rep('<input id="fn" required autocomplete="name">', '<input id="fn" name="nombre" required autocomplete="name">')
rep('<input id="fc" autocomplete="organization">', '<input id="fc" name="empresa" autocomplete="organization">')
rep('<input id="fe" type="email" required autocomplete="email">', '<input id="fe" name="email" type="email" required autocomplete="email">')
rep('<select id="fi">', '<select id="fi" name="interes">')
rep('<textarea id="fm" placeholder="Cuéntanos qué buscas"></textarea></div>',
    '<textarea id="fm" name="mensaje" placeholder="Cuéntanos qué buscas"></textarea></div>\n'
    '      <div class="full consent"><input type="checkbox" id="fok" name="acepto_privacidad" value="sí" required><label for="fok" style="margin:0;font-weight:500">He leído la <a href="privacidad.html" target="_blank">política de privacidad</a> y acepto que el club use mis datos para responder a esta solicitud.</label></div>')

# JS del envío
a = s.index("$('#f').addEventListener('submit',e=>{")
b = s.index("\n});", a) + len("\n});")
old = s[a:b]
assert "Prototipo" in old, old[:200]
s = s[:a] + r"""$('#f').addEventListener('submit',async e=>{
  e.preventDefault();const f=e.target,ok=$('#ok');ok.style.display='block';
  if(!$('#fn').value.trim()||!/^\S+@\S+\.\S+$/.test($('#fe').value)){ok.textContent='Rellena tu nombre y un email válido.';return}
  if(!$('#fok').checked){ok.textContent='Para enviarlo, marca la casilla de la política de privacidad.';return}
  const btn=f.querySelector('button[type=submit]');btn.disabled=true;ok.textContent='Enviando…';
  try{
    const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()});
    if(!r.ok)throw new Error(r.status);
    ok.innerHTML='<b>¡Gracias!</b> Hemos recibido tu mensaje. Te escribiremos en menos de una semana con el dossier y una propuesta.';f.reset();
  }catch(err){
    const body=encodeURIComponent(`Nombre: ${$('#fn').value}\nEmpresa: ${$('#fc').value}\nEmail: ${$('#fe').value}\nInterés: ${$('#fi').value}\n\n${$('#fm').value}`);
    ok.innerHTML='No se ha podido enviar. Escríbenos a <b>voleibolmundet@gmail.com</b> o <a href="mailto:voleibolmundet@gmail.com?subject=Patrocinio%20CV%20Mundet&body='+body+'">abre tu correo con el mensaje preparado</a>.';
  }finally{btn.disabled=false}
});""" + s[b:]

# ---------- Notas internas fuera ----------
s, n = re.subn(r'\s*<p class="note sample">[^<]*</p>', "", s)
assert n == 2, n
rep('<p class="note">Paquetes de ejemplo: contenidos y precios a definir con la junta del club.</p>',
    '<p class="note">Cada propuesta se prepara a medida: escríbenos y te enviamos el dossier con las condiciones.</p>')

# ---------- Reproductor de YouTube ----------
rep('<dialog id="art">',
    '<dialog id="ytDlg" aria-label="Vídeo de YouTube"><button class="x" id="ytX" aria-label="Cerrar">×</button><div id="ytFrame"></div><div class="ytBar"><b id="ytTit"></b><a id="ytOpen" href="#" target="_blank" rel="noopener">Abrir en YouTube →</a></div></dialog>\n<dialog id="art">')
rep("let IG={};", r"""let IG={};
/* Vídeos de YouTube dentro de la web: el reproductor solo se carga al pulsar (no hay cookies de YouTube antes) */
const YT_CH='UC64OHiwkMUjKaYqMaw85R2A';
function openYT(href,title){
  let src,m=href.match(/[?&]v=([\w-]{6,})/);
  if(m)src=`https://www.youtube-nocookie.com/embed/${m[1]}?autoplay=1&rel=0&modestbranding=1`;
  else if(/\/live\/?$/.test(href))src=`https://www.youtube.com/embed/live_stream?channel=${YT_CH}&autoplay=1`;
  else return false;
  $('#ytFrame').innerHTML=`<iframe src="${src}" title="${esc(title||'Vídeo del CV Mundet')}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>`;
  $('#ytTit').textContent=title||'CV Mundet en YouTube';$('#ytOpen').href=href;$('#ytDlg').showModal();return true}
const closeYT=()=>{$('#ytDlg').close()};
$('#ytX').onclick=closeYT;
$('#ytDlg').addEventListener('click',e=>{if(e.target.id==='ytDlg')closeYT()});
$('#ytDlg').addEventListener('close',()=>{$('#ytFrame').innerHTML=''});
document.addEventListener('click',e=>{
  const a=e.target.closest('a[href*="youtube.com/watch"],a[href$="@CVMundet/live"]');
  if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;
  const t=a.querySelector('b')?.textContent||(a.id==='liveBar'?'En directo · '+$('#liveT').textContent:a.textContent.trim());
  if(openYT(a.href,t))e.preventDefault()});""")

# ---------- Pie: enlaces legales ----------
rep("""    </div>
  </div>
</footer>""", """    </div>
  </div>
  <div class="wrap legal"><span>© Club Voleibol AA Llars Mundet</span><a href="aviso-legal.html">Aviso legal</a><a href="privacidad.html">Privacidad</a><span>Esta web no usa cookies. Los vídeos de YouTube solo se cargan si los abres.</span></div>
</footer>""")

open(p, "w", encoding="utf-8").write(s)
print("ok")
