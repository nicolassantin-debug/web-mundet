"""Familias: buscador de categoría por año de nacimiento y bloque «Dónde entrenamos».
Uso: python3 tools/patch_familias2.py site/index.html
Categorías 2026-27 (RFEVB / FCVB): júnior 2007-08, juvenil 2009-10, cadete 2011-12, infantil 2013-14, alevín 2015-16, benjamín 2017-18.
Cada temporada nueva: sumar 1 a CAT_BASE en el JS (año de inicio de temporada).
"""
import sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


MAPS = "https://www.google.com/maps/search/?api=1&amp;query=41.4232076%2C2.1585710"
ROUTE = "https://com-shi-va.barcelona.cat/es/plan_your_route?desde=&amp;hasta=41.42320763393713,2.158570959948397&amp;hasta_txt=Centre+Esportiu+Municipal+del+Carmel"

html = f'''
      <div class="famMore">
        <div class="fmc rv" id="categoria">
          <div class="tag">Temporada 2026–27</div>
          <h3>¿En qué equipo jugaría?</h3>
          <p>Elige el año de nacimiento y te decimos su categoría y nuestros equipos de esa edad.</p>
          <label class="fmSel"><span>Año de nacimiento</span><select id="yearSel"><option value="">Elige un año</option></select></label>
          <div id="catOut" class="catOut" aria-live="polite"></div>
        </div>
        <div class="fmc rv" id="pabellon">
          <div class="tag">Dónde entrenamos</div>
          <h3>CEM El Carmel</h3>
          <p>Entrenamos y jugamos en casa en el pabellón del Centre Esportiu Municipal del Carmel, en el barrio del Carmel (Horta-Guinardó).</p>
          <ul class="fmList">
            <li><b>Horarios</b><span>Cada equipo tiene los suyos: te los enviamos cuando nos escribas.</span></li>
            <li><b>Partidos en casa</b><span>El sénior masculino juega casi siempre en sábado a las 16:00: consulta el calendario en <a href="#resultados">Resultados</a>. La cantera juega durante el fin de semana.</span></li>
          </ul>
          <div class="fmBtns"><a class="btn y" href="{MAPS}" target="_blank" rel="noopener">Ver en el mapa</a><a class="btn ghost" href="{ROUTE}" target="_blank" rel="noopener">Cómo llegar en transporte público</a></div>
        </div>
      </div>'''

rep('''      <div class="head rv"><div><div class="tag">Únete al club</div>''',
    html.lstrip('\n') + '\n' + '''      <div class="head rv"><div><div class="tag">Únete al club</div>''')

css = '''
/* ---- familias: categoría por año y pabellón ---- */
.famMore{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:16px 0 clamp(60px,8vw,100px)}
@media(max-width:860px){.famMore{grid-template-columns:1fr}}
.fmc{background:var(--paper);border:1px solid var(--line);border-radius:28px;padding:clamp(22px,3vw,34px);display:flex;flex-direction:column;gap:12px}
.fmc h3{font-size:clamp(26px,3vw,34px);line-height:1.05}
.fmc>p{color:var(--soft)}
.fmSel{display:flex;flex-direction:column;gap:6px;font-weight:750;font-size:14px}
.fmSel select{font:inherit;font-size:17px;font-weight:700;padding:13px 16px;border-radius:14px;border:1px solid var(--line);background:var(--paper2);color:var(--ink);max-width:280px}
.catOut:empty{display:none}
.catOut{border-radius:20px;background:var(--paper2);padding:18px 20px;display:flex;flex-direction:column;gap:10px;animation:fadeV .4s ease}
.catOut .cat{font-size:clamp(26px,3vw,32px);font-weight:900;font-stretch:125%;line-height:1}
.catOut .cat small{display:block;font-size:13px;font-weight:700;font-stretch:100%;color:var(--soft);margin-top:6px}
.catTeams{display:flex;flex-wrap:wrap;gap:6px}
.catTeams span{background:var(--paper);border:1px solid var(--line);border-radius:99px;padding:5px 12px;font-size:13.5px;font-weight:700}
.catTeams span i{font-style:normal;color:var(--soft);font-weight:600}
.catOut .btn{align-self:flex-start}
.catOut .note{font-size:13px;color:var(--soft)}
.fmList{list-style:none;margin:4px 0 0;padding:0;display:grid;gap:10px}
.fmList li{display:grid;grid-template-columns:130px 1fr;gap:10px;padding:12px 0;border-top:1px solid var(--line)}
.fmList b{font-weight:800}.fmList span{color:var(--soft)}.fmList a{color:var(--hot);font-weight:750}
@media(max-width:600px){.fmList li{grid-template-columns:1fr;gap:2px}}
.fmBtns{display:flex;flex-wrap:wrap;gap:10px;margin-top:auto;padding-top:8px}
.fmc .btn.ghost{background:transparent;color:var(--ink);border:1.5px solid var(--line)}
'''
rep('</style>', css + '</style>')

js = r'''
/* familias: categoría por año de nacimiento (temporada que empieza en CAT_BASE) */
const CAT_BASE=2026;
const CATS=[[20,null,'Sénior','',['SFB','SMB'],'También el primer equipo masculino (Primera Nacional) y el sénior femenino A (Primera División).'],
  [19,18,'Júnior','',['JM','JF']],[17,16,'Juvenil','',['JVM','JVF','JVFE','JVME','CJE']],[15,14,'Cadete','',['CDM','CDF','CDFE','CJE']],
  [13,12,'Infantil','',['INF','PRE']],[11,10,'Alevín','',['ALE','PRE']],[9,8,'Benjamín','',[]]];
function catFor(y){const a=CAT_BASE-y;for(const c of CATS){if(c[1]===null?a>=c[0]:a<=c[0]&&a>=c[1])return c}return null}
function famMail(y,cat){const b=`Hola,\n\nMe gustaría recibir información para apuntar a mi hijo/a al club.\n\nNombre del jugador o jugadora:\nAño de nacimiento: ${y}${cat?` (${cat})`:''}\n¿Ha jugado antes a voleibol? ¿Dónde?:\nTeléfono de contacto:\n\nGracias.`;
  return `mailto:voleibolmundet@gmail.com?subject=${encodeURIComponent('Quiero apuntarme al CV Mundet')}&body=${encodeURIComponent(b)}`}
function initCat(d){const sel=$('#yearSel');if(!sel||sel.dataset.ok)return;sel.dataset.ok=1;
  for(let y=CAT_BASE-7;y>=CAT_BASE-25;y--)sel.insertAdjacentHTML('beforeend',`<option value="${y}">${y}${y===CAT_BASE-25?' o antes':''}</option>`);
  const T={};((d.cantera||{}).equipos||[]).forEach(e=>T[e.id]=e);
  sel.onchange=()=>{const y=+sel.value,o=$('#catOut');if(!y){o.innerHTML='';return}
    const c=catFor(y);if(!c||!c[4].length){o.innerHTML=`<div class="cat">${c?c[2]:'Aún es pronto'}<small>Nacidos en ${y}</small></div><p>De momento no tenemos un equipo de esa edad, pero escríbenos: te contamos cuándo puede empezar.</p><a class="btn y" href="${famMail(y,c&&c[2])}">Escribir al club →</a>`;return}
    const yrs=c[1]===null?`${CAT_BASE-c[0]} o antes`:`${CAT_BASE-c[0]} y ${CAT_BASE-c[1]}`;
    const tm=c[4].filter(id=>T[id]).map(id=>`<span>${esc(T[id].nombre)} <i>· ${esc(T[id].tipo==='Escolar'?'escolar':T[id].liga)}</i></span>`).join('');
    o.innerHTML=`<div class="cat">${c[2]}<small>Nacidos en ${yrs}</small></div>${tm?`<div class="catTeams">${tm}</div>`:''}${c[5]?`<p class="note">${c[5]}</p>`:''}<a class="btn y" href="${famMail(y,c[2])}">Quiero apuntarle →</a><p class="note">Orientativo: en las ligas escolares las edades pueden variar un poco. Te lo confirmamos al escribirnos.</p>`}}
'''
rep('function render(d){', js + 'function render(d){')
rep('function render(d){', 'function render(d){\n  try{initCat(d)}catch(e){}')

open(path, "w", encoding="utf-8").write(s)
print("ok")
