"""Genera las páginas sueltas (404, aviso legal, privacidad). Los datos que debe dar el club van marcados con PEND(...)."""
import sys, os
SITE = sys.argv[1]
def PEND(t): return f'<mark class="pend">[PENDIENTE: {t}]</mark>'
HEAD = """<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · CV Mundet</title><meta name="robots" content="{robots}"><link rel="icon" type="image/png" href="/favicon.png"><meta name="theme-color" content="#0a1d45">
<style>
@font-face{{font-family:'Archivo';font-weight:400 900;font-stretch:62% 125%;font-display:swap;src:url(/fonts/archivo-latin.woff2) format('woff2')}}
:root{{color-scheme:light dark;--navy:#0a1d45;--sun:#ffd21f;--hot:#ff5a36;--paper:light-dark(#fff,#0c1838);--ink:light-dark(#0a1d45,#eef2ff);--soft:light-dark(#4a5878,#a9b5d6);--line:light-dark(#dfe4ef,#22336a)}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 Archivo,system-ui,sans-serif}}
.top{{background:var(--navy);color:#fff;padding:18px 0}}.top a{{color:#fff;text-decoration:none;font-weight:800;display:inline-flex;gap:12px;align-items:center;font-stretch:115%}}.top img{{width:40px;height:40px}}
.w{{max-width:820px;margin:0 auto;padding:0 22px}}main{{padding:48px 0 70px}}
h1{{font-stretch:125%;font-weight:900;font-size:clamp(34px,6vw,54px);line-height:1.05;margin:0 0 18px}}h2{{font-stretch:115%;font-size:23px;margin:36px 0 8px}}
p,li{{color:var(--soft)}}a{{color:var(--hot);font-weight:700}}table{{border-collapse:collapse;width:100%}}td{{border-bottom:1px solid var(--line);padding:8px 6px;vertical-align:top}}td:first-child{{font-weight:750;width:38%;color:var(--ink)}}
.pend{{background:#ffd21f;color:#0a1d45;padding:0 4px;border-radius:4px;font-weight:700}}
.btn{{display:inline-block;margin-top:18px;background:var(--sun);color:var(--navy);text-decoration:none;padding:12px 24px;border-radius:99px;font-weight:800}}
footer{{border-top:1px solid var(--line);padding:22px 0;font-size:14px;color:var(--soft)}}
</style></head><body><div class="top"><div class="w"><a href="/"><img src="/img/escudo.png" alt="">CV Mundet</a></div></div><main><div class="w">"""
FOOT = """</div></main><footer><div class="w">© Club Voleibol AA Llars Mundet · <a href="/aviso-legal.html">Aviso legal</a> · <a href="/privacidad.html">Privacidad</a></div></footer></body></html>"""
CLUB = "Club Voleibol AA Llars Mundet"
pages = {}
pages["404.html"] = ("Página no encontrada", "noindex", """<h1>Esta pelota se ha ido fuera</h1><p>La página que buscas no existe o ha cambiado de sitio. La web del club se ha renovado: crónicas, resultados, cantera y patrocinio están ahora en la portada.</p><a class="btn" href="/">Ir a la portada</a>""")
pages["aviso-legal.html"] = ("Aviso legal", "index,follow", f"""<h1>Aviso legal</h1>
<p>En cumplimiento de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico (LSSI-CE), estos son los datos del titular de esta web.</p>
<table>
<tr><td>Titular</td><td>{CLUB} {PEND('denominación oficial exacta, tal como figura en el registro')}</td></tr>
<tr><td>NIF</td><td>{PEND('NIF de la entidad')}</td></tr>
<tr><td>Domicilio social</td><td>{PEND('domicilio social')}</td></tr>
<tr><td>Registro</td><td>{PEND('número de inscripción en el Registre d’Entitats Esportives de la Generalitat de Catalunya')}</td></tr>
<tr><td>Email</td><td>voleibolmundet@gmail.com</td></tr>
<tr><td>Teléfono</td><td>612 53 73 40 (laborables de 10:00 a 18:00)</td></tr>
</table>
<h2>Objeto</h2><p>Esta web informa sobre la actividad del club: equipos, partidos, resultados, crónicas, inscripciones y patrocinio. Su uso es gratuito y no requiere registro.</p>
<h2>Propiedad intelectual</h2><p>Los textos, fotografías, carteles, logotipos y el diseño de esta web pertenecen al club o a sus autores y se usan con su autorización. No se pueden reproducir con fines comerciales sin permiso. Los logotipos de los patrocinadores pertenecen a sus respectivas empresas.</p>
<h2>Imágenes de jugadoras y jugadores</h2><p>Las fotografías de deportistas, y en especial las de menores de edad, se publican con la autorización de las personas interesadas o de sus padres, madres o tutores. Si apareces en una imagen y quieres que la retiremos, escríbenos a voleibolmundet@gmail.com y lo haremos lo antes posible.</p>
<h2>Enlaces</h2><p>La web enlaza con las redes sociales del club (Instagram, YouTube, Facebook, TikTok) y con formularios de Google. El club no se hace responsable del contenido ni de las políticas de esos servicios.</p>
<h2>Responsabilidad</h2><p>Intentamos que la información (resultados, horarios, crónicas) sea correcta y esté al día, pero puede contener errores u omisiones. Para datos oficiales de competición, consulta la federación correspondiente.</p>""")
pages["privacidad.html"] = ("Política de privacidad", "index,follow", f"""<h1>Política de privacidad</h1>
<p>Cómo trata el club los datos personales que nos envías a través de esta web, de acuerdo con el Reglamento General de Protección de Datos (RGPD) y la Ley Orgánica 3/2018 (LOPDGDD).</p>
<h2>Responsable</h2><p>{CLUB} · NIF {PEND('NIF')} · {PEND('domicilio social')} · voleibolmundet@gmail.com</p>
<h2>Qué datos recogemos y para qué</h2>
<ul><li><b>Formulario de patrocinio</b>: nombre, empresa, email, interés y mensaje. Los usamos solo para responder a tu solicitud y enviarte el dossier y la propuesta de patrocinio.</li>
<li><b>Formularios de pruebas de acceso y de entrenadores</b>: se rellenan en Google Forms. El club usa esos datos solo para organizar las pruebas o contactar con los candidatos.</li></ul>
<h2>Base legal</h2><p>Tu consentimiento, que das al marcar la casilla del formulario, y el interés en atender la solicitud que nos haces. Puedes retirarlo cuando quieras.</p>
<h2>Cuánto tiempo los guardamos</h2><p>Mientras dure la relación o la conversación sobre tu solicitud, y como máximo dos años después del último contacto, salvo que una ley obligue a conservarlos más tiempo.</p>
<h2>Quién más los ve</h2><p>No cedemos tus datos a terceros. La web está alojada en Netlify, que recibe los mensajes del formulario y actúa como encargado del tratamiento. Netlify es una empresa de Estados Unidos adherida al Marco de Privacidad de Datos UE-EE. UU. Los formularios de pruebas y entrenadores los gestiona Google.</p>
<h2>Tus derechos</h2><p>Puedes pedir acceso, rectificación, supresión, oposición, limitación y portabilidad de tus datos escribiendo a voleibolmundet@gmail.com. Si crees que no los hemos tratado bien, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener">aepd.es</a>).</p>
<h2>Cookies</h2><p>Esta web no usa cookies ni herramientas de seguimiento. La tipografía se sirve desde la propia web. Los vídeos de YouTube solo se cargan cuando pulsas para verlos; a partir de ese momento se aplican las condiciones de YouTube.</p>
<p style="margin-top:36px;font-size:14px">Última actualización: {PEND('fecha de publicación')}</p>""")
for f,(t,rob,body) in pages.items():
    open(os.path.join(SITE,f),"w",encoding="utf-8").write(HEAD.format(title=t,robots=rob)+body+FOOT)
print("ok", list(pages))
