"""Cambios pedidos tras ver la web publicada (21-12-2026):
1. Fotos sin título (galería de inicio y «La jornada en fotos»).
2. Resultados: dejar claro que es solo el primer equipo.
3. Cantera: arreglar los iconos V/D del resumen de cada equipo.
4. Patrocinio: balón de voley nuevo que cruza la red de lado a lado.
Uso: python3 tools/patch_feedback1.py site/index.html
"""
import math, sys

path = sys.argv[1]
s = open(path, encoding="utf-8").read()


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)


# 1 · fotos sin título
rep('<img src="${i}" alt="${t}" loading="lazy"><figcaption>${t}</figcaption></figure>',
    '<img src="${i}" alt="${t}" loading="lazy"></figure>')
rep('<img src="${esc(f)}" alt="${esc(t)}" loading="lazy"><figcaption>${esc(t)}</figcaption></figure>',
    '<img src="${esc(f)}" alt="${esc(t)}" loading="lazy"></figure>')

# 2 · resultados = primer equipo
rep('<div class="tag">Sénior masculino · Primera Nacional</div><h1>Resultados</h1><p>Calendario, marcadores y números de la temporada 2026–27.</p>',
    '<div class="tag">Primer equipo · Sénior masculino · Primera Nacional</div><h1>Resultados</h1>'
    '<p>Calendario, marcadores y números del primer equipo en la temporada 2026–27. '
    'Los resultados de los equipos base están en <a href="#cantera">Cantera</a> y las crónicas del sénior femenino, en <a href="#cronicas">Crónicas</a>.</p>')
rep('.kEmpty{color:var(--soft)}',
    '.kEmpty{color:var(--soft)}\n.pageHead p a{color:var(--sun);font-weight:750}')

# 3 · cantera: iconos V/D (la clase .form chocaba con la de Resultados)
rep('.kt .rec{display:flex;justify-content:space-between;align-items:center;font-weight:850;font-stretch:125%;font-size:15px}\n'
    '.form{display:flex;gap:4px}.form i{width:10px;height:10px;border-radius:50%;background:var(--sun)}.form i.l{background:var(--line)}',
    '.kt .rec{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:850;font-stretch:125%;font-size:15px}\n'
    '.kt .recN{white-space:nowrap}.kt .recN.none{font-size:12.5px;font-weight:650;font-stretch:100%;color:var(--soft)}\n'
    '.kform{display:flex;gap:4px}.kform i{font-style:normal;width:22px;height:22px;border-radius:7px;display:grid;place-items:center;font-size:11px;font-weight:900;font-stretch:100%;background:var(--sun);color:var(--navy)}'
    '.kform i.l{background:#ffffff1f;color:#ffffffb3}')
rep('<span class="rec">${v}V – ${ms.length-v}D<span class="form" aria-label="Últimos resultados">${ms.slice(0,5).map(p=>`<i class="${kWin(p)?\'\':\'l\'}"></i>`).join(\'\')}</span></span>',
    '<span class="rec">${ms.length?`<span class="recN">${v}V – ${ms.length-v}D</span><span class="kform" aria-label="Últimos resultados">${ms.slice(0,5).map(p=>`<i class="${kWin(p)?\'\':\'l\'}" title="${kWin(p)?\'Victoria\':\'Derrota\'}">${kWin(p)?\'V\':\'D\'}</i>`).join(\'\')}</span>`:\'<span class="recN none">Aún sin partidos</span>\'}</span>')

# 4 · balón nuevo
R = 78


def P(a, r=R):
    return f"{r*math.cos(math.radians(a)):.1f} {r*math.sin(math.radians(a)):.1f}"


def C(a):
    return P(a - 50, R * .62)


regs = "".join(
    f'<path fill="{"#ffd21f" if i % 2 else "#1d4fb8"}" d="M0 0Q{C(i*60)} {P(i*60)}A{R} {R} 0 0 1 {P(i*60+60)}Q{C(i*60+60)} 0 0Z"/>'
    for i in range(6))
seams = "".join(
    f'<path d="M0 0Q{C(i*60)} {P(i*60)}"/><path d="M{P(i*60+8,R*.18)}Q{P(i*60-22,R*.72)} {P(i*60+30)}" stroke-opacity=".28"/>'
    for i in range(6))
ball = (f'<g id="ball" transform="translate(250 150)">'
        f'<circle id="trail2" r="{R}" fill="#ffd21f" opacity="0"/><circle id="trail1" r="{R}" fill="#ffd21f" opacity="0"/>'
        f'<g id="bSpin">{regs}<g fill="none" stroke="#0a1d45" stroke-width="2.2" stroke-linecap="round">{seams}</g></g>'
        f'<circle r="{R}" fill="url(#bShade)"/></g>')

a = s.index('<g id="ball">')
b = s.index('</g>\n      </svg>', a) + len('</g>')
s = s[:a] + ball + s[b:]
rep('<pattern id="net"',
    '<radialGradient id="bShade" cx=".32" cy=".28" r=".85"><stop offset="0" stop-color="#fff" stop-opacity=".6"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>\n          <pattern id="net"')
rep('#ball{transform-box:fill-box;transform-origin:center}', '#trail1,#trail2{transform-box:fill-box}')

a = s.index('/* bouncing ball */')
b = s.index('requestAnimationFrame(loop);\n}', a) + len('requestAnimationFrame(loop);\n}')
s = s[:a] + '''/* rally ball: cruza la red de lado a lado */
if(!RM){
  const ball=$('#ball'),spin=$('#bSpin'),sh=$('#shadow'),t1=$('#trail1'),t2=$('#trail2');
  const pos=t=>{const p=(t/1700)%2,dir=p<1?1:-1,u=p%1;          // u: 0→1 en cada cruce
    return{x:250+dir*(u*2-1)*150,y:205-Math.sin(u*Math.PI)*150,u,dir}};
  let t0=null,rot=0,last=0;
  const loop=t=>{t0??=t;const e=t-t0,q=pos(e),dt=Math.min(e-last,50);last=e;
    rot+=q.dir*dt*.45;
    const sq=q.u<.05||q.u>.95?.92:1;
    ball.setAttribute('transform',`translate(${q.x.toFixed(1)} ${q.y.toFixed(1)}) scale(${(2-sq).toFixed(2)} ${sq})`);
    spin.setAttribute('transform',`rotate(${rot.toFixed(1)})`);
    [[t1,90,.14],[t2,180,.07]].forEach(([c,lag,o])=>{const k=pos(Math.max(e-lag,0));c.setAttribute('transform',`translate(${(k.x-q.x).toFixed(1)} ${(k.y-q.y).toFixed(1)}) scale(.9)`);c.setAttribute('opacity',o)});
    const h=(205-q.y)/150;
    sh.setAttribute('cx',q.x.toFixed(1));sh.setAttribute('rx',(85-h*40).toFixed(1));sh.setAttribute('opacity',(.42-h*.22).toFixed(2));
    requestAnimationFrame(loop)};
  requestAnimationFrame(loop);
}''' + s[b:]
open(path, "w", encoding="utf-8").write(s)
print("ok")
