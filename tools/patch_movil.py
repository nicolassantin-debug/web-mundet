"""Ajustes tras revisar la web entera en móvil (21-12-2026).
Uso: python3 tools/patch_movil.py site/index.html
"""
import sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# Cantera: solo el último fin de semana abierto; los anteriores se despliegan
rep("""  const out=CANT.jornadas.map(j=>{const ps=kSort(j.partidos.filter(kShow));if(!ps.length)return'';const v=ps.filter(kWin).length;
    return `<article class="wk"><div class="wkH">""",
    """  let nW=0;
  const out=CANT.jornadas.map(j=>{const ps=kSort(j.partidos.filter(kShow));if(!ps.length)return'';const v=ps.filter(kWin).length,shut=nW++>0;
    return `<article class="wk${shut?' shut':''}"><div class="wkH">""")
rep("""<a href="${IGPOST(j.post)}" target="_blank" rel="noopener">Ver el post en Instagram →</a></div><div class="cGrid">${ps.map(p=>kmCard(p,true,'',j.post)).join('')}</div></article>`}).join('');""",
    """<a href="${IGPOST(j.post)}" target="_blank" rel="noopener">Ver el post en Instagram →</a></div><div class="cGrid">${ps.map(p=>kmCard(p,true,'',j.post)).join('')}</div>${shut?`<button class="wkMore" type="button" aria-expanded="false">Ver los ${ps.length} partidos <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M6 9l6 6 6-6"/></svg></button>`:''}</article>`}).join('');""")
rep("""  $('#kList').innerHTML=out||'<p class="kEmpty">Sin partidos para este filtro.</p>';""",
    """  $('#kList').innerHTML=out||'<p class="kEmpty">Sin partidos para este filtro.</p>';
  $$('#kList .wkMore').forEach(b=>b.onclick=()=>{const a=b.closest('.wk');a.classList.remove('shut');b.remove();observeNew&&observeNew()});""")

# Resultados: el texto de cabecera también menciona el femenino A, que sí aparece en la página
rep('<p>Calendario, marcadores y números del primer equipo en la temporada 2026–27. '
    'Los resultados de los equipos base están en <a href="#cantera">Cantera</a> y las crónicas del sénior femenino, en <a href="#cronicas">Crónicas</a>.</p>',
    '<p>Calendario, marcadores y números del primer equipo en la temporada 2026–27. Más abajo, los resultados del sénior femenino A. '
    'Los equipos base tienen los suyos en <a href="#cantera">Cantera</a>.</p>')

css = '''
/* ---- móvil (revisión 21-12) ---- */
.brand{white-space:nowrap}
.wk.shut .cGrid{display:none}
.wkMore{display:flex;align-items:center;gap:8px;margin-top:4px;background:var(--paper2);color:inherit;border:1px solid var(--line);border-radius:99px;padding:10px 18px;font:inherit;font-weight:750;font-size:14.5px;cursor:pointer}
.wkMore svg{width:16px;height:16px}
.wk.shut{margin-top:22px}
@media(max-width:820px){.nav nav{min-height:calc(100svh - 72px);overflow-y:auto}}
@media(max-width:860px){.hero .stage{order:0;max-width:320px;margin-top:6px}}
@media(max-width:600px){
 .brand{font-size:16px;gap:8px}.brand img{width:36px;height:36px}
 .tiles{grid-template-columns:1fr 1fr;gap:10px}.tile{aspect-ratio:3/4;padding:14px;border-radius:18px}.tile h3{font-size:19px}.tile p{font-size:12.5px}
 .igGrid,.igGrid.can,.ytGrid{display:grid;grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:80%;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin-right:calc(-1*clamp(16px,4vw,40px));padding-right:clamp(16px,4vw,40px);padding-bottom:6px;scrollbar-width:none}
 .igGrid.can{grid-auto-columns:46%}
 .igGrid::-webkit-scrollbar,.ytGrid::-webkit-scrollbar{display:none}
 .igGrid>*,.ytGrid>*{scroll-snap-align:start}
 .season{grid-template-columns:1fr 1fr;gap:10px}.season>div{padding:14px}
 .kTeams{grid-template-columns:1fr 1fr;gap:8px}.kt{padding:11px 12px;border-radius:14px}.kt b{font-size:14.5px}.kt small{font-size:11.5px}
 .kt .rec{flex-direction:column;align-items:flex-start;gap:6px}.kform{gap:3px}.kform i{width:19px;height:19px;font-size:10px;border-radius:6px}
 .btn.big{font-size:16px;padding:16px 20px;width:100%;justify-content:space-between}
}
'''
rep('</style>', css + '</style>')

open(path, "w", encoding="utf-8").write(s)
print("ok")
