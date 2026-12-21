import sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b,1)
CSS="""
/* ===== Únete al club ===== */
.join{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
@media(max-width:900px){.join{grid-template-columns:1fr}}
.jc{background:var(--paper);border:1px solid var(--line);border-radius:24px;padding:26px;display:flex;flex-direction:column;gap:12px}
.jc .st{align-self:flex-start;font-size:12.5px;font-weight:800;border-radius:99px;padding:4px 11px;background:var(--paper2);color:var(--soft)}
.jc .st.on{background:var(--sun);color:var(--navy)}
.jc h3{font-size:24px}
.jc p{color:var(--soft)}
.jc .btn{margin-top:auto;align-self:flex-start;background:var(--navy);color:#fff}
:root[data-theme=dark] .jc .btn{background:var(--sun);color:var(--navy)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .jc .btn{background:var(--sun);color:var(--navy)}}
.hist{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:clamp(20px,4vw,50px);align-items:start;margin-top:56px}
@media(max-width:900px){.hist{grid-template-columns:1fr}}
.hist ol{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.hist li{display:grid;grid-template-columns:96px minmax(0,1fr);gap:14px;align-items:baseline}
.hist li b{font-stretch:125%;font-weight:900;font-size:22px;color:var(--hot)}
"""
i=s.rfind("</style>"); s=s[:i]+CSS+s[i:]
rep("""  <section class="band2">
    <div class="wrap">
      <div class="head rv"><div><div class="tag">Explora</div>""", """  <section class="band2" id="unete">
    <div class="wrap">
      <div class="head rv"><div><div class="tag">Únete al club</div><h2>Juega, entrena,<br>forma parte</h2></div><p>Buscamos jugadoras, jugadores y entrenadores de todas las edades para la temporada 2026–27.</p></div>
      <div class="join">
        <article class="jc rv"><span class="st on">Abiertas</span><h3>Pruebas de acceso</h3><p>¿Quieres jugar en el Mundet? Apúntate a las pruebas de acceso de la temporada 2026–27 y te contamos días y horarios.</p><a class="btn" href="https://forms.gle/MDorZE46wShV5EPX8" target="_blank" rel="noopener">Apuntarme a las pruebas →</a></article>
        <article class="jc rv"><span class="st">Cerradas hasta el 1 de septiembre</span><h3>Inscripciones</h3><p>Las nuevas inscripciones se abren a partir del 1 de septiembre. Si tienes dudas sobre equipos, categorías o cuotas, escríbenos.</p><a class="btn" href="mailto:voleibolmundet@gmail.com?subject=Inscripciones%20CV%20Mundet">Escribir al club →</a></article>
        <article class="jc rv"><span class="st on">Abierto todo el año</span><h3>Entrenadoras y entrenadores</h3><p>¿Te gustaría entrenar a uno de nuestros equipos? Déjanos tus datos y tu experiencia y te contactamos.</p><a class="btn" href="https://forms.gle/TyLF9RKabqVMtoTy5" target="_blank" rel="noopener">Quiero entrenar →</a></article>
      </div>
      <div class="hist" id="historia">
        <div class="rv"><div class="tag">Nuestra historia</div><h2>Más de 60 años<br>de voleibol</h2></div>
        <ol class="rv">
          <li><b>1961–62</b><span>Nace el club con su primer equipo femenino, en categoría escolar. En la temporada 1964–65 consigue el ascenso a categoría federada.</span></li>
          <li><b>1963–64</b><span>Se forman los primeros equipos masculinos.</span></li>
          <li><b>1975</b><span>Jugadores del club, con la selección provincial, son subcampeones de España en el II Campeonato Nacional de Selecciones Provinciales (Lugo).</span></li>
          <li><b>Décadas</b><span>Vicenç Puigdomènech Vila preside el club durante décadas y se convierte en una figura histórica del voleibol catalán y del deporte escolar de Barcelona.</span></li>
          <li><b>Hoy</b><span>Catorce equipos de alevín a sénior y el sénior masculino en Primera Nacional.</span></li>
        </ol>
      </div>
    </div>
  </section>

  <section class="band2">
    <div class="wrap">
      <div class="head rv"><div><div class="tag">Explora</div>""")
rep("""<a class="btn o" href="#resultados">Resultados</a><a class="btn o" href="#cantera">Cantera</a>""","""<a class="btn o" href="#resultados">Resultados</a><a class="btn o" href="#cantera">Cantera</a><a class="btn o" href="#unete">Únete</a>""")
open(p,"w",encoding="utf-8").write(s); print("ok")
