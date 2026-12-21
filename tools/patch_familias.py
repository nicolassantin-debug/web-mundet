"""Web orientada a familias (apuntarse por correo) y bloque «Hablemos de tu marca» con más aire.
Uso: python3 tools/patch_familias.py site/index.html
"""
import sys
from urllib.parse import quote

path = sys.argv[1]
s = open(path, encoding="utf-8").read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


MAIL = "voleibolmundet@gmail.com"
subj = "Quiero apuntarme al CV Mundet"
body = ("Hola,\n\nMe gustaría recibir información para apuntar a mi hijo/a al club.\n\n"
        "Nombre del jugador o jugadora:\nAño de nacimiento:\n¿Ha jugado antes a voleibol? ¿Dónde?:\n"
        "Teléfono de contacto:\n\nGracias.")
href = f"mailto:{MAIL}?subject={quote(subj)}&amp;body={quote(body)}"
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# ---------- bloque para familias ----------
fam = f'''<div class="fam rv" id="apuntate">
        <div>
          <div class="tag">Familias</div>
          <h2>¿Quiere jugar<br>en el Mundet?</h2>
          <p>Tenemos equipos masculinos y femeninos de alevín a sénior, escolares y federados, en el Poliesportiu Municipal El Carmel. Escríbenos y te orientamos.</p>
          <ol class="famSteps">
            <li><b>1</b><span><strong>Escríbenos</strong> con el nombre y el año de nacimiento de tu hijo o hija.</span></li>
            <li><b>2</b><span><strong>Te orientamos</strong> sobre el equipo, la categoría y los horarios que le corresponden.</span></li>
            <li><b>3</b><span><strong>Te explicamos</strong> cómo son las pruebas de acceso y la inscripción.</span></li>
          </ol>
        </div>
        <div class="famCta">
          <a class="btn y big mag" href="{href}">Quiero apuntar a mi hijo/a {ARROW}</a>
          <p class="famMail">o escribe a <a href="mailto:{MAIL}">{MAIL}</a><button type="button" class="copy" data-copy="{MAIL}">Copiar</button></p>
          <p class="famNote">El correo se abre con una plantilla preparada: solo tienes que completar los datos.</p>
        </div>
      </div>
      '''
rep('<section id="unete">\n    <div class="wrap">\n      <div class="head rv"><div><div class="tag">Únete al club</div><h2>Juega, entrena,<br>forma parte</h2></div><p>Buscamos jugadoras, jugadores y entrenadores de todas las edades para la temporada 2026–27.</p></div>',
    '<section id="unete">\n    <div class="wrap">\n      ' + fam +
    '<div class="head rv"><div><div class="tag">Únete al club</div><h2>Pruebas, inscripciones<br>y entrenadores</h2></div><p>Toda la información para la temporada 2026–27. Si tienes cualquier duda, escríbenos.</p></div>')
rep(f'<a class="btn" href="mailto:{MAIL}?subject=Inscripciones%20CV%20Mundet">Escribir al club →</a>',
    f'<a class="btn" href="{href}">Escribir al club →</a>')

# menú, portada y cantera
rep('<a href="#staff">Staff</a>\n    </nav>', '<a href="#staff">Staff</a><a class="navJoin" href="#apuntate">Apúntate</a>\n    </nav>')
rep('<a class="btn o" href="#unete">Únete</a></div>', '<a class="btn o" href="#apuntate">Apúntate</a></div>')
rep('<h1>Cantera</h1><p>De alevín a sénior B: los resultados de todos nuestros equipos, fin de semana a fin de semana.</p>',
    '<h1>Cantera</h1><p>De alevín a sénior B: los resultados de todos nuestros equipos, fin de semana a fin de semana.</p>'
    f'<p class="phCta"><a class="btn y" href="#apuntate">¿Quiere jugar en el Mundet? Apúntate {ARROW}</a></p>')

css_fam = '''
.fam{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(26px,4vw,60px);align-items:center;background:var(--navy);color:#fff;border-radius:32px;padding:clamp(26px,5vw,64px);margin-bottom:clamp(56px,8vw,100px);position:relative;overflow:hidden;scroll-margin-top:90px}
.fam::after{content:"";position:absolute;right:-90px;bottom:-90px;width:360px;aspect-ratio:1;background:url(img/escudo.png) center/contain no-repeat;opacity:.07;pointer-events:none}
.fam .tag{color:var(--sun)}
.fam h2{font-size:clamp(34px,5vw,60px);line-height:1;margin:10px 0 16px}
.fam>div>p{opacity:.85;font-size:18px;max-width:34em}
.famSteps{list-style:none;padding:0;margin:28px 0 0;display:grid;gap:14px}
.famSteps li{display:flex;gap:14px;align-items:center;font-size:16.5px}
.famSteps b{flex:none;width:38px;height:38px;border-radius:50%;background:var(--sun);color:var(--navy);display:grid;place-items:center;font-weight:900}
.famSteps strong{color:var(--sun)}
.famCta{display:flex;flex-direction:column;gap:14px;align-items:flex-start;position:relative;z-index:1}
.btn.big{font-size:18px;padding:19px 28px}
.famMail{font-size:15px;opacity:.9}.famMail a{color:#fff;font-weight:750}
.copy{background:#ffffff1f;color:#fff;border:0;border-radius:99px;padding:4px 12px;font:inherit;font-size:13px;font-weight:700;cursor:pointer;margin-left:8px}
.copy:hover{background:#ffffff33}
.famNote{font-size:13.5px;opacity:.65}
.navJoin{color:var(--sun)!important}
.phCta{margin-top:22px}
@media(max-width:860px){.fam{grid-template-columns:1fr}}
'''
rep('.jc .btn{margin-top:auto;align-self:flex-start;background:var(--ink);color:var(--paper)}',
    '.jc .btn{margin-top:auto;align-self:flex-start;background:var(--ink);color:var(--paper)}' + css_fam)

# botón copiar
rep('/* rally ball: cruza la red de lado a lado */',
    '''document.addEventListener('click',e=>{const b=e.target.closest('.copy');if(!b)return;
  navigator.clipboard?.writeText(b.dataset.copy).then(()=>{b.textContent='Copiado';setTimeout(()=>b.textContent='Copiar',1800)})});
/* rally ball: cruza la red de lado a lado */''')

# ---------- Hablemos de tu marca ----------
# la clase .cGrid de este bloque chocaba con la rejilla de Cantera
rep('<div class="wrap cGrid">\n    <div class="rv">\n      <h2>Hablemos de tu marca</h2>\n      <p class="lead">Te enviamos el dossier de patrocinio y preparamos una propuesta a medida en menos de una semana.</p>',
    '<img class="ball ctBall" data-spin src="img/escudo.png" alt="" aria-hidden="true">\n'
    '  <div class="wrap ctGrid">\n    <div class="rv">\n      <div class="tag">Patrocinio</div>\n      <h2>Hablemos<br>de tu marca</h2>\n'
    '      <p class="lead">Te enviamos el dossier de patrocinio y preparamos una propuesta a medida en menos de una semana.</p>\n'
    '      <ol class="ctSteps"><li><b>1</b>Nos escribes</li><li><b>2</b>Recibes el dossier</li><li><b>3</b>Propuesta a medida</li></ol>')
rep('.cGrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:50px}',
    '.ctGrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(40px,6vw,96px);align-items:center;position:relative;z-index:1}\n'
    '.contact{position:relative;overflow:hidden;padding-top:clamp(80px,10vw,140px)!important;padding-bottom:clamp(80px,10vw,140px)!important}\n'
    '.contact::before{content:"TU MARCA · TU MARCA · TU MARCA · ";position:absolute;left:-2%;bottom:-.18em;white-space:nowrap;font-weight:900;font-stretch:125%;font-size:clamp(90px,14vw,220px);line-height:1;color:var(--navy);opacity:.06;pointer-events:none;animation:ctMq 40s linear infinite}\n'
    '@keyframes ctMq{to{transform:translateX(-33.3%)}}\n'
    '.contact .tag{color:var(--navy);opacity:.75}\n'
    '.ctBall{left:auto;right:3%;top:40px;opacity:.18!important}\n'
    '.ctSteps{list-style:none;padding:0;margin:0 0 34px;display:flex;flex-wrap:wrap;gap:10px}\n'
    '.ctSteps li{display:flex;align-items:center;gap:10px;background:#ffffff73;border-radius:99px;padding:8px 16px 8px 8px;font-weight:750;font-size:15px}\n'
    '.ctSteps b{width:28px;height:28px;border-radius:50%;background:var(--navy);color:var(--sun);display:grid;place-items:center;font-size:13px}\n'
    '.contact .dl>div{background:#ffffff59;border-radius:18px;padding:16px 18px}\n'
    '.contact form{padding:clamp(24px,4vw,48px);gap:20px;box-shadow:0 40px 80px -30px #0a1d4599;transition:transform .5s cubic-bezier(.2,.8,.2,1)}\n'
    '.contact form:hover{transform:translateY(-4px)}')
rep('.contact h2{font-size:clamp(36px,6vw,64px)}', '.contact h2{font-size:clamp(44px,6.4vw,88px);line-height:.95;margin-top:10px}')
rep('@media(max-width:860px){.cGrid{grid-template-columns:1fr}}',
    '@media(max-width:860px){.ctGrid{grid-template-columns:1fr}}\n@media(prefers-reduced-motion:reduce){.contact::before{animation:none}}')

open(path, "w", encoding="utf-8").write(s)
print("ok")
