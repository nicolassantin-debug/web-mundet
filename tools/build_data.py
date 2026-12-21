import json, sys
OUT = sys.argv[1]

# Calendario oficial (CSV de la carpeta) + resultados (hoja "Ida y vuelta" y hojas de partido)
cal = [
 # j, fecha ISO, casa, rival, corto, pabellon, res, sets, cronica
 (1,  "2026-10-03T16:00", True,  "Club Voleibol Eivissa",   "Eivissa",        "CEM El Carmel", [1,3], None, None),
 (2,  "2026-10-11T17:00", False, "Hidropres CEVL'H",        "Hidropres L'H",  "Poliesportiu Municipal Gornal", [3,2], ["27-25","23-25","22-25","25-22","15-13"], "sm-j2"),
 (3,  "2026-10-17T16:00", True,  "CV Barberà",              "Barberà",        "CEM El Carmel", [3,1], ["18-25","25-18","25-16","25-14"], "sm-j3"),
 (4,  "2026-10-24T19:00", False, "Club Vòlei Olot",         "Vòlei Olot",     "CDM Pla de Llacs", [3,1], None, None),
 (5,  "2026-11-01T16:00", True,  "Vikings Volei Prat",      "Vikings Prat",   "CEM El Carmel", [3,1], ["25-23","29-27","20-25","25-11"], "sm-j5"),
 (6,  "2026-11-07T18:00", False, "CV Sant Martí Paltroneto","Sant Martí",     "CEM Espronceda", [3,1], None, None),
 (7,  "2026-11-14T16:00", True,  "Club Natació Sabadell",   "CN Sabadell",    "CEM El Carmel", [3,1], ["25-18","25-21","26-28","25-20"], "sm-j7"),
 (8,  "2026-11-22T14:00", False, "Club Vòlei Arcs",         "Vòlei Els Arcs", "Pavelló Club Vòlei Els Arcs", [2,3], None, None),
 (9,  "2026-11-28T16:00", True,  "Kizuna Vòlei Manresa",    "Kizuna Manresa", "CEM El Carmel", [0,3], None, None),
 (10, "2026-12-06T17:00", False, "CV Manacor",              "CV Manacor",     "Poliesportiu Na Capellera", [3,0], ["25-21","25-20","25-20"], "sm-j10"),
 (11, "2026-12-12T16:00", True,  "CVS Tren de Sóller",      "Tren de Sóller", "CEM El Carmel", [3,0], ["25-19","25-20","25-18"], "sm-j11"),
 (12, "2026-12-20T16:00", False, "Club Voleibol Eivissa",   "Eivissa",        "Poliesportiu Des Viver", None, None, None),
 (13, "2027-01-16T16:00", True,  "Hidropres CEVL'H",        "Hidropres L'H",  "CEM El Carmel", None, None, None),
 (14, "2027-01-24T13:00", False, "CV Barberà",              "Barberà",        "IEM Elisa Badía", None, None, None),
 (15, "2027-01-30T16:00", True,  "Club Vòlei Olot",         "Vòlei Olot",     "CEM El Carmel", None, None, None),
 (16, "2027-02-07T17:00", False, "Vikings Volei Prat",      "Vikings Prat",   "Pabellón Julio Méndez", None, None, None),
 (17, "2027-02-13T16:00", True,  "CV Sant Martí Paltroneto","Sant Martí",     "CEM El Carmel", None, None, None),
 (18, "2027-02-20T14:30", False, "Club Natació Sabadell",   "CN Sabadell",    "CN Sabadell · Les Naus, pab. 3", None, None, None),
 (19, "2027-02-27T16:00", True,  "Club Vòlei Arcs",         "Vòlei Els Arcs", "CEM El Carmel", None, None, None),
 (20, "2027-03-06T16:00", False, "Kizuna Vòlei Manresa",    "Kizuna Manresa", "Ateneu Les Bases", None, None, None),
 (21, "2027-03-13T16:00", True,  "CV Manacor",              "CV Manacor",     "CEM El Carmel", None, None, None),
 (22, "2027-03-20T19:15", False, "CVS Tren de Sóller",      "Tren de Sóller", "Poliesportiu Son Angelats", None, None, None),
]
calendario = [dict(j=j, fecha=f, casa=c, rival=r, corto=k, pabellon=p, res=res, sets=s, cronica=cr)
              for j, f, c, r, k, p, res, s, cr in cal]

def cro(**k):
    k.setdefault("equipo", "SM")
    return k

cronicas = [
 cro(id="sm-j11", fecha="2026-12-12", jornada="Jornada 11", rival="CVS Tren de Sóller", local=True,
     marcador=[3,0], sets=["25-19","25-20","25-18"], foto="img/partido/p1.jpg",
     titulo="Un muro en El Carmel: 3–0 al Tren de Sóller",
     entradilla="Doce puntos de bloqueo, la mejor recepción del curso y solo 57 puntos cedidos. Mundet cierra la primera vuelta con su octava victoria.",
     texto=[
      "El sénior masculino despidió la primera vuelta en casa con un partido muy serio ante el CVS Tren de Sóller: 3–0 (25-19, 25-20, 25-18) y 75 puntos a 57. Fue la segunda victoria seguida sin ceder un set, después de la de Manacor.",
      "La base fue la recepción. El equipo recibió en positivo el 72% de los saques del rival, cinco puntos por encima de su media, y Miguel Alcañiz firmó un partido casi perfecto en la línea de pase: 92% positiva en 25 recepciones. Con el balón en la mano del colocador, el side-out llegó al 66%.",
      "Arriba mandó Nicolau Joustra. El central acabó con 15 puntos, 7 en ataque con un 54% de eficacia y nada menos que 8 bloqueos, la mitad de los 12 que sumó el equipo. Jan Joustra (14 puntos y 2 aces) y Leo Oreo (10) completaron el trío de cabeza, y Sergio Ares aportó 8 puntos sin un solo error en ataque.",
      "El único susto llegó en el primer set, cuando el Tren de Sóller encadenó seis puntos seguidos para pasar del 6-4 al 6-10. Mundet no se descompuso: tras sus propios errores recuperó el saque el 74% de las veces, y el set acabó 25-19.",
      "Desde el saque también se notó el paso adelante: 50% de break, por encima de la media del curso, con 4 aces y 8 errores en 74 saques. Y el equipo bajó a 24 errores propios, por debajo de los 28 que promediaba."],
     claves=[["Puntos de bloqueo","12"],["Recepción positiva","72%"],["Break sacando","50%"],["Eficacia en ataque","31%"]],
     mvp="Nicolau Joustra",
     anotadores=[["Nicolau Joustra",15],["Jan Joustra",14],["Leo Oreo",10],["Sergio Ares",8]],
     analista={"bien":["El bloqueo sigue siendo un arma diferencial en la categoría.","La recepción sostiene el juego: con buen pase, casi la mitad de las colocaciones acaban en punto.","El saque en potencia rinde: con él se ganó el 65% de los puntos, frente al 45% del flotante."],
               "mejorar":["Cortar antes las rachas en contra, pidiendo el tiempo muerto a la segunda o tercera bola perdida.","El contraataque baja al 19% de eficacia: hay que castigar más la segunda oportunidad.","Recuperar el porcentaje de asistencia (36%, por debajo del 42% de media) buscando más al central, la colocación que más acaba en punto."]}),
 cro(id="sm-j10", fecha="2026-12-06", jornada="Jornada 10", rival="CV Manacor", local=False,
     marcador=[3,0], sets=["25-21","25-20","25-20"], foto="img/masc-a.jpg",
     titulo="Mallorca sin despeinarse: 3–0 en Manacor",
     entradilla="Solo 17 errores propios, el mínimo de la temporada, y la mejor eficacia en ataque del curso para ganar a domicilio sin ceder un set.",
     texto=[
      "Victoria de oficio en Na Capellera. Mundet ganó 0–3 al CV Manacor (21-25, 20-25, 20-25) en un partido que se explica por la limpieza: 17 errores propios, casi la mitad que su media hasta entonces (30,6), frente a 33 puntos regalados por el rival, once por set.",
      "En ataque el equipo dio su mejor versión del curso hasta ese día: 37% de eficacia, con 28 puntos y solo 5 errores o bloqueos en 62 ataques. Jan Joustra fue el máximo anotador con 15 puntos, y Richard el atacante más eficaz (47%, 8 puntos en 15 ataques).",
      "No fue una tarde fácil en recepción: 55% positiva, con la zona 5 como foco de problemas. Aun así, el side-out llegó al 74% porque la primera bola se cerró bien: el 46% de las recepciones que acabaron en ataque se convirtieron en punto directo.",
      "El bloqueo volvió a sumar (10 puntos, 6 de Nicolau Joustra) y desde el saque destacó Leo Oreo, con 2 aces y un solo error en 12 saques. La mejor fase del partido llegó con una rotación que dejó un parcial de 15-9 y un 90% de side-out."],
     claves=[["Errores propios","17"],["Eficacia en ataque","37%"],["Side-out","74%"],["Puntos regalados por el rival","33"]],
     mvp="Jan Joustra",
     anotadores=[["Jan Joustra",15],["Richard",9],["Nicolau Joustra",9],["Leo Oreo",5]],
     analista={"bien":["Partido muy limpio: el balance de errores no forzados fue de +18.","Side-out de primera bola muy sólido.","El bloqueo sigue sumando puntos."],
               "mejorar":["Los finales de set: a partir del 20 se ganó solo el 42% de los puntos.","La recepción negativa sale cara: unos 5 puntos perdidos solo por la calidad del pase.","Repartir el juego en los momentos calientes, que hoy fueron casi siempre a la misma mano."]}),
 cro(id="sm-j7", fecha="2026-11-14", jornada="Jornada 7", rival="Club Natació Sabadell", local=True,
     marcador=[3,1], sets=["25-18","25-21","26-28","25-20"], foto="img/partido/p3.jpg",
     titulo="17 bloqueos para frenar al CN Sabadell",
     entradilla="Récord de bloqueo de la temporada y el mejor break del curso. El tercer set se escapó 26-28, pero Mundet lo cerró en el cuarto.",
     texto=[
      "El CN Sabadell se encontró con un muro en El Carmel. Mundet ganó 3–1 (25-18, 25-21, 26-28, 25-20) con 17 puntos de bloqueo, la cifra más alta de la temporada, y un 53% de break sacando, también el mejor registro del curso.",
      "Nicolau Joustra volvió a ser el jugador más determinante: 18 puntos, 12 de ellos en ataque con un 63% de eficacia, y 6 bloqueos. Jan Joustra sumó 15 y Dario Sanchez 13, mientras Sergio Ares fue el mejor desde el saque, con 2 aces.",
      "Los dos primeros sets fueron de dominio local. En el tercero el Sabadell apretó en recepción, el side-out de Mundet bajó (55% en el global del partido) y el set se fue 26-28 en un final ajustado.",
      "La reacción llegó desde el saque y el bloqueo: en el cuarto set el equipo volvió a meter presión al rival y lo cerró 25-20. Queda como deberes una cifra alta de errores propios (42), en un partido largo de 188 puntos."],
     claves=[["Puntos de bloqueo","17"],["Break sacando","53%"],["Recepción positiva","70%"],["Errores propios","42"]],
     mvp="Nicolau Joustra",
     anotadores=[["Nicolau Joustra",18],["Jan Joustra",15],["Dario Sanchez",13],["Sergio Ares",9]],
     analista={"bien":["Bloqueo diferencial: 17 puntos.","Un saque que presiona: cuando el rival recibió mal, Mundet ganó el 67% de esos puntos.","Nicolau convierte casi tres de cada cuatro balones que le llegan."],
               "mejorar":["Darle más balones al central, que solo recibió el 13% de las colocaciones.","La recepción negativa sale cara: con mal pase, el side-out cae al 33%.","Preparar mejor los tiempos muertos para que de verdad corten las rachas."]}),
 cro(id="sm-j5", fecha="2026-11-01", jornada="Jornada 5", rival="Vikings Volei Prat", local=True,
     marcador=[3,1], sets=["25-23","29-27","20-25","25-11"], foto="img/masc-b.jpg",
     titulo="Nicolau Joustra, 10 bloqueos ante los Vikings",
     entradilla="Un 29-27 de infarto en el segundo set y un 25-11 final para cerrar el partido. El central firmó 22 puntos.",
     texto=[
      "Partido de dos caras ante el Vikings Volei Prat, resuelto 3–1 (25-23, 29-27, 20-25, 25-11). Los dos primeros sets se decidieron en el último suspiro, el segundo después de un largo intercambio de bolas de set que acabó 29-27.",
      "La figura fue Nicolau Joustra: 22 puntos, 12 en ataque con un 65% de eficacia y 10 bloqueos, más de la mitad de los 16 del equipo. Jan Joustra (16) y Sergio Ares (14) acompañaron en ataque, y Richard sostuvo la recepción con un 87% positiva en 39 balones.",
      "Tras el 2-0 el ataque perdió chispa: la eficacia bajó del 32% de los dos primeros sets al 14% a partir del tercero, y el Prat se llevó el set 20-25. En el cuarto Mundet apretó desde el saque (47% de break en el partido) y no dio opción: 25-11."],
     claves=[["Puntos de bloqueo","16"],["Recepción positiva","73%"],["Break sacando","47%"],["Eficacia en ataque","24%"]],
     mvp="Nicolau Joustra",
     anotadores=[["Nicolau Joustra",22],["Jan Joustra",16],["Sergio Ares",14],["Richard",7]],
     analista={"bien":["Richard sostiene la recepción (87% positiva).","El bloqueo suma: 16 puntos.","Nicolau rinde mucho cuando le llega el balón."],
               "mejorar":["El bajón de la segunda mitad del partido: revisar ataques con fatiga acumulada.","Repartir más el juego para que el bloqueo rival no se cierre sobre el mismo atacante.","Medir el saque por cómo recibe el rival, no solo por los aces."]}),
 cro(id="sm-j3", fecha="2026-10-17", jornada="Jornada 3", rival="CV Barberà", local=True,
     marcador=[3,1], sets=["18-25","25-18","25-16","25-14"], foto="img/masc-c.jpg",
     titulo="Remontada de autoridad ante el Barberà",
     entradilla="Un 0-4 de salida y un primer set perdido. Después, tres sets de dominio con el mejor side-out de la temporada.",
     texto=[
      "El estreno en casa en liga empezó torcido: 0-4 de salida y primer set para el CV Barberà (18-25). Desde ahí Mundet cambió el partido y ganó los tres siguientes con claridad: 25-18, 25-16 y 25-14.",
      "La clave fue la recepción y la primera bola. El equipo recibió en positivo el 75% de los saques y convirtió en punto directo el 58% de las recepciones que acabaron en ataque. El side-out llegó al 76%, el mejor del curso.",
      "Jan Joustra fue el hombre del partido: 20 puntos (15 en ataque, 2 bloqueos y 3 aces) y un 87% de recepción positiva. Sergio Ares sumó 11 con un 45% de eficacia y Nicolau Joustra atacó con un 55%. En la dirección, Nicolas Santin repartió 30 asistencias con un 47% de acierto.",
      "Respecto a Hospitalet, el equipo mejoró en 9 de 11 indicadores y bajó de 41 a 30 errores propios."],
     claves=[["Side-out","76%"],["Recepción positiva","75%"],["Eficacia en ataque","33%"],["Ases","5"]],
     mvp="Jan Joustra",
     anotadores=[["Jan Joustra",20],["Sergio Ares",11],["Nicolau Joustra",10],["Vidal Martinez",9]],
     analista={"bien":["Side-out de primera bola muy sólido (58%).","Jan Joustra sostiene la recepción.","La siete es la bola más rentable: 80% de eficacia."],
               "mejorar":["El contraataque no castiga: 15% de eficacia frente al 48% tras recepción.","Tener una salida segura preparada para cortar las rachas en contra.","Revisar la bola alta, la menos rentable del partido."]}),
 cro(id="sm-j2", fecha="2026-10-11", jornada="Jornada 2", rival="Hidropres CEVL'H", local=False,
     marcador=[3,2], sets=["27-25","23-25","22-25","25-22","15-13"], foto="img/masc-d.jpg",
     titulo="Primera victoria, al tie-break en L'Hospitalet",
     entradilla="Por debajo 1–2, Mundet levantó el partido en el Gornal. 112 a 110 en puntos: el triunfo más ajustado posible.",
     texto=[
      "La primera victoria de la temporada llegó por la vía más dura. Tras ganar el primer set 27-25, Mundet perdió los dos siguientes (23-25 y 22-25) y se vio contra las cuerdas. Remontó con un 25-22 y cerró el tie-break 15-13. En puntos, 112 a 110.",
      "Jan Joustra fue el máximo anotador con 22 puntos (18 en ataque, 2 bloqueos y 2 aces). Nicolau Joustra fue el atacante más eficaz, con un 44%, y uno de los pilares del bloqueo: 6 de los 16 puntos del equipo en la red. Richard aguantó la recepción con un 80% positiva en 25 balones.",
      "No fue un partido brillante en ataque (22% de eficacia, con 23 errores o bloqueos), pero el bloqueo y la paciencia sostuvieron al equipo: el rival cometió 41 errores, 14 más que Mundet en errores no forzados."],
     claves=[["Puntos de bloqueo","16"],["Recepción positiva","60%"],["Side-out","62%"],["Eficacia en ataque","22%"]],
     mvp="Jan Joustra",
     anotadores=[["Jan Joustra",22],["Nicolau Joustra",16],["Richard",11],["Sergio Ares",9]],
     analista={"bien":["Bloqueo: 16 puntos.","Con recepción buena, el 64% de las colocaciones acabó en punto.","La siete, la bola más rentable (75%)."],
               "mejorar":["El bajón en la segunda mitad del partido: la eficacia de ataque cayó del 38% al 12%.","Repartir más el juego entre atacantes.","Revisar la pipe, la bola menos rentable."]}),
]

# Crónicas del sénior femenino A, escritas a partir de los posts de resultados del club en Instagram
IGP = "https://www.instagram.com/voleibolmundet/p/"
def sf(id, fecha, fecha_txt, rival, local, marcador, titulo, entradilla, texto, claves, sets=None):
    return dict(id=id, equipo="SF", fecha=fecha, fecha_txt=fecha_txt, jornada="Equipo A · 1a División",
                rival=rival, local=local, marcador=marcador, sets=sets or [], foto=f"img/ig/{id}-foto.jpg",
                titulo=titulo, entradilla=entradilla, texto=texto, claves=claves, fuente="instagram")
cronicas_sf = [
 sf("sf-monjos","2026-12-12T18:00","fin de semana del 12–13 dic","CV Monjos",True,[1,3],
    "Tarde irregular ante el Monjos",
    "El femenino A cae 1–3 en casa en un partido de altibajos, con el K1 como gran asignatura pendiente.",
    ["El Monjos se llevó los tres puntos de la pista de Mundet en un partido muy irregular de las locales. La fase de K1, la recepción y el primer ataque, fue la que más se resintió y la que impidió al equipo sostener su juego.",
     "Es la segunda derrota seguida tras la de Lleida y el año se cierra con un balance de cinco victorias y cinco derrotas. El mensaje del vestuario es claro: seguir trabajando para alcanzar los objetivos de la temporada."],
    [["Sets","1–3"],["Balance","5V–5D"],["Derrotas seguidas","2"]]),
 sf("sf-lleida","2026-11-28T18:00","fin de semana del 28–29 nov","Cecell Lleida",True,[0,3],
    "Las líderes sufren en Mundet",
    "Derrota 0–3 ante el Cecell Lleida, invicto, en un partido en el que los tres sets se decidieron por dos puntos.",
    ["El femenino A plantó cara a las primeras clasificadas, todavía invictas, en un partido muy disputado. Ningún set se escapó por más de dos puntos: 23–25, 24–26 y 26–28.",
     "El resultado corta una racha de cinco victorias seguidas, pero el club destaca el trabajo que hay detrás y el gran papel de las jugadoras. El objetivo, seguir sumando en las próximas jornadas."],
    [["Sets","0–3"],["Puntos","73–79"],["Balance","5V–4D"]], ["23-25","24-26","26-28"]),
 sf("sf-arcs","2026-11-22T18:00","fin de semana del 21–22 nov","Volei Els Arcs",True,[3,1],
    "Quinta victoria seguida",
    "El femenino A gana 3–1 al Volei Els Arcs y llega lanzado al duelo contra las líderes.",
    ["Mundet empezó con el marcador claramente a favor y dominó los dos primeros sets. En el tercero las visitantes supieron apretar y alargaron el partido, pero el equipo lo resolvió en el cuarto.",
     "Son cinco victorias seguidas, y además la revancha del 3–0 encajado en Els Arcs al inicio de la temporada. El siguiente rival: el Cecell Lleida, líder invicto."],
    [["Sets","3–1"],["Victorias seguidas","5"],["Balance","5V–3D"]]),
 sf("sf-vilassar","2026-11-14T18:00","fin de semana del 14–15 nov","Vòlei Vilassar",True,[3,0],
    "Partido controlado y puestos de promoción",
    "Victoria 3–0 ante el Vòlei Vilassar, la cuarta seguida, que mete al equipo en zona de promoción.",
    ["El femenino A firmó un partido muy controlado ante el Vilassar y no concedió ningún set.",
     "Los tres puntos colocan al equipo en puestos de promoción y alargan la racha a cuatro victorias consecutivas. La consigna: mantener este nivel en los partidos que vienen."],
    [["Sets","3–0"],["Victorias seguidas","4"],["Balance","4V–3D"]]),
 sf("sf-barbera","2026-11-07T18:00","fin de semana del 7–8 nov","CV Barberà",True,[3,1],
    "La buena dinámica continúa",
    "El femenino A gana 3–1 al CV Barberà y suma su tercera victoria seguida.",
    ["Victoria 3–1 que confirma la buena dinámica del equipo: cada semana el grupo está más cerca del resultado que busca.",
     "Más allá del marcador, se nota la mejora a nivel de equipo respecto al inicio de la temporada."],
    [["Sets","3–1"],["Victorias seguidas","3"],["Balance","3V–3D"]]),
 sf("sf-esplugues","2026-11-01T18:00","fin de semana del 31 oct–1 nov","CV Esplugues",False,[3,2],
    "Remontada en Esplugues",
    "De 2–0 en contra a 3–2: el femenino A da la vuelta a un partido muy exigente fuera de casa.",
    ["El CV Esplugues ganó los dos primeros sets y puso el partido muy cuesta arriba. El equipo no se rindió, igualó el marcador y se llevó el tie-break.",
     "Es la segunda victoria seguida y, según el club, la dinámica que hace falta para alcanzar el objetivo de entrar en el grupo de promoción."],
    [["Sets","3–2"],["Remontada","desde 0–2"],["Balance","2V–3D"]]),
 sf("sf-santesteve","2026-10-24T18:00","fin de semana del 24–25 oct","Fakoy Sant Esteve",True,[3,0],
    "Primera victoria de la temporada",
    "El femenino A estrena su casillero con un 3–0 ante el Fakoy Sant Esteve.",
    ["Después de un arranque complicado llegó una primera victoria merecida, sin ceder ningún set.",
     "Los primeros puntos en la clasificación sirven para coger confianza. Toca seguir trabajando para que lleguen más."],
    [["Sets","3–0"],["Primera victoria","✓"],["Balance","1V–3D"]]),
 sf("sf-monjos-ida","2026-10-17T18:00","fin de semana del 17–18 oct","CV Monjos",False,[0,3],
    "Mal inicio en Monjos",
    "Derrota 3–0 en la pista del CV Monjos.",
    ["El equipo empezó muy mal y no consiguió entrar en el partido, aunque supo ver qué estaba fallando.",
     "Hay mucho trabajo por delante, pero los ánimos siguen arriba."],
    [["Sets","0–3"],["Balance","0V–3D"]]),
 sf("sf-lleida-ida","2026-10-10T18:00","principios de octubre","Cecell Lleida",False,[1,3],
    "Un rival superior en Lleida",
    "El femenino A cae 3–1 ante el Cecell Lleida, que impuso su ritmo.",
    ["Partido complicado ante un rival superior que marcó el ritmo. Mundet arrancó un set, pero no supo aprovechar los momentos más bajos de las locales para meterse de verdad en el partido.",
     "Toca seguir trabajando y aprender de los errores para mejorar."],
    [["Sets","1–3"]]),
 sf("sf-arcs-ida","2026-10-10T17:00","principios de octubre","Volei Els Arcs",False,[0,3],
    "Tropiezo en Els Arcs",
    "Derrota 3–0 en un partido flojo del femenino A.",
    ["Faltó controlar el error y apretar con el saque, como exige la categoría.",
     "Un inicio de temporada con dificultades: toca analizar qué falla, trabajarlo y dar un paso adelante."],
    [["Sets","0–3"]]),
]
cronicas += cronicas_sf

# Cantera: resultados de los equipos base, sacados de los posts semanales del club en Instagram (texto + carteles)
EQUIPOS = [
 ("SFB","Sénior femenino B","2a División","Federado"),
 ("SMB","Sénior masculino B","Liga catalana","Federado"),
 ("JM","Júnior masculino","Liga catalana","Federado"),
 ("JF","Júnior femenino","2a División","Federado"),
 ("JVM","Juvenil masculino","2a División","Federado"),
 ("JVF","Juvenil femenino","4a División","Federado"),
 ("CDM","Cadete masculino","2a División","Federado"),
 ("CDF","Cadete femenino","4a División","Federado"),
 ("JVFE","Juvenil femenino","Escolar","Escolar"),
 ("JVME","Juvenil mixto","Escolar","Escolar"),
 ("CJE","Cadete-juvenil","Escolar","Escolar"),
 ("CDFE","Cadete femenino","Escolar","Escolar"),
 ("INF","Infantil mixto","Escolar","Escolar"),
 ("PRE","Preinfantil","Escolar","Escolar"),
 ("ALE","Alevín mixto","Escolar","Escolar"),
]
H, F, N = True, False, None   # en casa / fuera / sin dato
J = [
 ("12–13 dic","2026-12-12","DhEZrlEgps7",[
  ("SFB","CV Cerdanyola Verd",F,3,2,"Remontada y victoria a domicilio ante un rival muy fuerte, peleando hasta el último punto."),
  ("SMB","AEE Jaume Balmes",H,0,3,"El resultado no acompañó, pero el nivel de juego mejora semana a semana."),
  ("JM","Caracas Júnior",H,3,1,"Tres puntos en casa para seguir creciendo en esta primera fase."),
  ("JF","AE Infant Jesús",F,3,1,"Victoria que rompe la mala racha."),
  ("JVF","CV Sant Andreu",F,3,2,None),("CDF","CV Sant Andreu",F,3,1,None),
  ("CDFE","AEE La Sedeta A",H,3,1,None),("INF","CE Joan Roca",H,0,3,None),("PRE","CE Jesús Maria A",H,2,3,None)]),
 ("5–6 dic","2026-12-05","Dg0VlgTCyzk",[]),
 ("28–29 nov","2026-11-28","Dgf0oRmAua1",[
  ("SFB","CV Encamp",H,1,3,"Gran segundo set ante un rival muy ordenado en defensa; el marcador no refleja el buen juego."),
  ("SMB","CE Infant Jesús A",F,0,3,"Sets muy ajustados: el equipo compitió hasta el último punto."),
  ("JM","CE Hortons",F,3,0,"Tres puntos fuera que mantienen al equipo líder."),
  ("JF","CV Sant Andreu",H,2,3,None),("JVM","CV Andorra",F,2,3,None),("JVF","AEE Jaume Balmes",H,0,3,None),
  ("CDM","CV Andorra",F,3,0,None),("CDF","AEE Jaume Balmes",H,0,3,None),("JVFE","CV Badalona",F,3,0,None),
  ("CDFE","Escola Pia",F,3,0,None),("INF","CV Murs Montjuïc",H,0,3,None),("PRE","Escola Proa",F,0,3,None),
  ("ALE","CEV L'Hospitalet",F,1,2,"Derrota por la mínima tras un partido muy bien jugado: la victoria está cerca.")]),
 ("21–22 nov","2026-11-21","DgLpltJArRk",[
  ("SFB","Cecell Lleida",H,1,3,"Buen ataque y muchos rallies largos ante un rival muy acertado en defensa."),
  ("SMB","Sènior Blanc VSF",F,3,0,"Tercera victoria del equipo."),
  ("JM","CV Murs Montjuïc",F,2,3,"Se escapa el tie-break por detalles ante un rival muy contundente."),
  ("JF","Virolai",H,2,3,"Gran inicio de partido; el tie-break se decidió por muy poco."),
  ("JVM","AEE Jaume Balmes",F,3,2,None),("JVF","Virolai",H,3,1,None),("CDM","AEE Jaume Balmes",F,3,0,None),
  ("CDF","Virolai",H,1,3,None),("JVME","La Sedeta",F,3,1,None),("JVFE","Escola Pineda",F,1,3,None),
  ("CDFE","Lycée Français Gavà",H,3,1,None),("ALE","Fundació Teresianes",H,1,2,"Otro 1–2 ajustado y unos ánimos que se oyeron como nunca.")]),
 ("14–15 nov","2026-11-14","Df8SQY-gsAg",[
  ("SFB","AEE Ins Montserrat",F,1,3,"Reacción para ganar el tercer set; mucho que aprender para volver más fuertes."),
  ("SMB","AE Sandor B",H,0,3,"Primer set muy igualado ante un rival con mucha actitud."),
  ("JM","Magic Viladecans",H,3,0,None),("JF","AEE Ins Montserrat",F,2,3,None),("JVM","CV Sant Andreu",H,3,0,None),
  ("JVF","Juventut Les Corts",F,3,1,None),("CDM","CV Sant Andreu",H,3,2,None),("CDF","Juventut Les Corts",F,3,0,None),
  ("JVFE","Escola Virolai",H,3,1,None),("JVME","Volei Ciutat Vella",F,1,3,None),("CDFE","Vòlei Els Arcs",F,0,3,None),
  ("INF","Escola Orlandai A",F,1,3,None),("ALE","CV Murs Montjuïc",F,1,2,"Otro set ganado y un equipo cada vez más tranquilo con la pelota.")]),
 ("7–8 nov","2026-11-07","DfmmvHJDmv8",[
  ("SFB","SD Espanyol",F,3,0,"Victoria cómoda y trabajada para seguir entre las cuatro primeras."),
  ("SMB","Multiverse M",F,1,3,"Partido muy disputado ante un rival potente y con experiencia."),
  ("JM","AEE Ins Montserrat",H,3,0,None),("JF","CV SM Paltroneto",F,1,3,None),("JVM","CV Murs Montjuïc",H,0,3,None),
  ("JVF","Vòlei Proa",F,3,0,None),("CDM","CV Murs Montjuïc",H,2,3,None),("CDF","Vòlei Proa",F,3,1,None),
  ("JVFE","Escola Sadako A",F,1,3,None),("CJE","Immaco Anna Ravell",H,1,3,None),("INF","Lycée Français",H,1,3,None),
  ("PRE","CV Sant Just Blanc",F,0,3,None),("ALE","Club Juventut Les Corts",F,1,2,"Un set ganado y cada vez más pelotas que pasan la red.")]),
 ("31 oct–1 nov","2026-10-31","DfWeyWxAjbP",[
  ("JM","CV Sant Just",F,3,1,"Tres puntos importantes fuera de casa: el equipo marca su estilo de juego.")]),
 ("24–25 oct","2026-10-24","DfDpn4IgowQ",[
  ("SFB","CV Les Franqueses",N,3,2,"Victoria en el tie-break tras un partido de idas y venidas."),
  ("SMB","CV Sant Just",H,3,1,"Segunda victoria seguida, remontando tras perder el primer set."),
  ("JF","SD Espanyol",H,3,0,None),("JVM","CV SM Paltroneto",F,0,3,None),("JVF","La Salle Bonanova",H,3,1,None),
  ("CDM","CV SM Paltroneto",F,3,2,None),("CDF","La Salle Bonanova",H,0,3,None),("JVME","AEE La Sedeta A",F,2,3,None),
  ("JVFE","AEE Ins Montserrat",F,3,2,None),("PRE","Lycée Français B",H,3,1,None),("ALE","AEE Jaume Balmes B",H,1,2,None)]),
 ("17–18 oct","2026-10-17","DexRMVOggsw",[
  ("SFB","Alpicat Volei",N,1,3,"Un tercer set muy sólido; queda pulir detalles y ganar regularidad."),
  ("SMB","CV Castelldefels B",H,3,0,"Partido muy completo, imponiendo el ritmo desde el inicio."),
  ("JM","AE Sandor A",H,3,0,None),("JF","Sagrat Cor Diputació",F,3,0,None),("JVM","Balàfia Vòlei",H,3,0,None),
  ("JVF","Montserrat / St. Gervasi",F,3,1,None),("CDM","Balàfia Vòlei",H,3,1,None),("CDF","Montserrat / St. Gervasi",F,3,1,None),
  ("JVFE","Escolapis Sarrià A",H,2,3,None),("CDFE","CELH A. Rumbau",F,0,3,None),("PRE","RMSI Sports",F,0,3,None),
  ("ALE","CV Sant Just",F,1,2,"Para muchos, el primer partido de su vida. ¡Y con un set ganado!")]),
 ("10–11 oct","2026-10-10","DefXy5iAtPU",[
  ("SFB","CV Cerdanyola Verd",N,1,3,None),("SMB","CE Infant Jesús A",H,1,3,None),
  ("JM","Caracas Júnior",F,3,2,"Segunda victoria, dando la vuelta al partido.")]),
 ("3–4 oct","2026-10-03","DeMgTX8gp6w",[
  ("SMB","AEE Jaume Balmes",N,1,3,"Debut con un set ganado y mucho espíritu de lucha."),
  ("JF","Infant Jesús",H,2,3,"Remontada hasta el tie-break en un partido muy disputado."),
  ("JVF","CV Sant Andreu Blau",H,3,0,None),("CDF","CV Sant Andreu Blau",H,3,1,None)]),
]
cantera = {
 "nota": "Resultados de los equipos base sacados de los posts semanales del club en Instagram (texto y carteles). Sin nombres de jugadores menores.",
 "instagram": "https://www.instagram.com/voleibolmundet/",
 "equipos": [dict(id=a, nombre=b, liga=c, tipo=d) for a,b,c,d in EQUIPOS],
 "jornadas": [dict(finde=f, fecha=fe, post=p, partidos=[dict(eq=e, rival=r, local=l, res=[m,o], **({"nota":n} if n else {})) for e,r,l,m,o,n in ps]) for f,fe,p,ps in J if ps],
}

# Mini crónicas del sénior masculino para las jornadas sin hoja de estadística, a partir de los posts del club en Instagram
def sm(j, fecha, rival, local, marcador, titulo, entradilla, texto, claves):
    return dict(id=f"sm-j{j}", equipo="SM", fecha=fecha, jornada=f"Jornada {j}", rival=rival, local=local,
                marcador=marcador, sets=[], foto=f"img/ig/sm-j{j}-foto.jpg", titulo=titulo, entradilla=entradilla,
                texto=texto, claves=claves, fuente="instagram", mini=True)
cronicas_sm_ig = [
 sm(9, "2026-11-28", "Kizuna Vòlei Manresa", True, [0,3],
    "Las lesiones pasan factura ante el Manresa",
    "Segunda derrota seguida del sénior masculino, que no encontró la manera de meterse en el partido en El Carmel.",
    ["Un arranque muy flojo en recepción en el primer set condicionó todo lo que vino después. El equipo consiguió estabilizarse, pero nunca llegó a sacar la cabeza para darle la vuelta al partido.",
     "Las lesiones están marcando mucho la dinámica del grupo. Aun así, el trabajo de las primeras jornadas mantiene a Mundet en una posición de la tabla que da tranquilidad para seguir confiando en el camino."],
    [["Sets","0–3"],["Balance","6V–3D"],["Racha","2 derrotas"]]),
 sm(8, "2026-11-22", "Club Vòlei Arcs", False, [2,3],
    "Tropiezo en el tie-break de Els Arcs",
    "Derrota 2–3 en un mal día, con bajas, lesiones y poca intensidad desde el inicio.",
    ["El sénior masculino cayó en el quinto set en un partido en el que nunca encontró su mejor versión. Las bajas y las lesiones se notaron, igual que la falta de intensidad y concentración desde el primer punto.",
     "El club lo resume como un pequeño contratiempo en un camino largo: toca sobreponerse, revisar los errores y mirar hacia delante."],
    [["Sets","2–3"],["Balance","6V–2D"],["Punto sumado","1"]]),
 sm(6, "2026-11-07", "CV Sant Martí Paltroneto", False, [3,1],
    "Derbi de ciudad con tres puntos",
    "Victoria 3–1 a domicilio ante el Sant Martí Paltroneto en el derbi barcelonés de la categoría.",
    ["Partido muy peleado por los dos equipos, en el que Mundet controló el juego desde el inicio hasta el pitido final.",
     "Las pequeñas desconexiones siguen haciendo grandes a los rivales y complicaron finales de set que estaban encarrilados, pero el equipo crece en los momentos decisivos. Tres puntos muy importantes para acercarse al primer objetivo de la temporada."],
    [["Sets","3–1"],["Balance","5V–1D"],["Racha","5 victorias"]]),
 sm(4, "2026-10-24", "Club Vòlei Olot", False, [3,1],
    "Remontada y tres puntos en Olot",
    "Tras ceder el primer set por la mínima, el saque y el bloqueo-defensa dieron a Mundet el control del partido.",
    ["Desplazamiento difícil y un rival que puso al equipo contra las cuerdas al principio. Mundet volvió a salir dormido y dejó escapar una ventaja muy cómoda en el primer set, que acabó perdiendo por la mínima.",
     "A partir del segundo set el saque fue mucho más contundente, el bloqueo y la defensa se sintieron cómodos y el equipo impuso su ritmo para cerrar el partido sin sufrir."],
    [["Sets","3–1"],["Balance","3V–1D"],["Racha","3 victorias"]]),
 sm(1, "2026-10-03", "Club Voleibol Eivissa", True, [1,3],
    "Un debut que supo a poco",
    "Vuelta a Primera Nacional con derrota 1–3 ante un Eivissa con jugadores de mucha experiencia y calidad.",
    ["Buen partido del primer equipo, aunque con muchas fases del juego por mejorar. Mundet fue por delante en todos los sets y tuvo opciones de llevarse el premio.",
     "La buena defensa y la experiencia del rival, sumadas a los errores propios, inclinaron la balanza hacia el equipo visitante. No fue el mejor inicio posible del regreso a la categoría, pero el mensaje fue claro: seguir trabajando."],
    [["Sets","1–3"],["Balance","0V–1D"],["Categoría","1a Nacional"]]),
]
cronicas += cronicas_sm_ig
for c in cronicas:
    if c["equipo"] == "SM":
        c["foto"] = f"img/ig/{c['id']}-foto.jpg"

_ids={c["id"] for c in cronicas}
for m in calendario:
    if m["res"] and f"sm-j{m['j']}" in _ids: m["cronica"]=f"sm-j{m['j']}"


# Carteles de la cantera del último fin de semana (post del club en Instagram)
_cart={"SFB":"sfb","SMB":"smb","JM":"jm","JF":"jf","JVF":"jvf","CDF":"cdf","CDFE":"cdfe","INF":"inf","PRE":"pre"}
for _p in cantera["jornadas"][0]["partidos"]:
    if _p["eq"] in _cart: _p["img"]=f"img/ig/can-j11-{_cart[_p['eq']]}.jpg"
for _j in cantera["jornadas"][1:]:
    for _p in _j["partidos"]: _p["img"]=f"img/ig/can/{_j['post']}-{_p['eq'].lower()}.jpg"


# orden de las crónicas: la más reciente primero; el mismo fin de semana, el masculino antes
cronicas.sort(key=lambda c: (c["fecha"][:10], c["equipo"] == "SM"), reverse=True)

temporada = {
  "competicion": "Primera Nacional",
  "nota_stats": "Medias de los partidos con hoja de estadística (jornadas 2, 3, 5, 7, 10 y 11).",
  "numeros": [["Side-out","64,9%"],["Recepción positiva","68%"],["Bloqueos por partido","11,4"],["Eficacia en ataque","28%"]],
  "lideres": [
    ["Máximo anotador","Jan Joustra","104 puntos"],
    ["Mejor atacante","Nicolau Joustra","54% de eficacia"],
    ["Rey del bloqueo","Nicolau Joustra","38 puntos de bloqueo"],
    ["Mejor receptor","Miguel Alcañiz","71% positiva"],
    ["Mejor defensa","Sergio Ares","70% positiva"],
    ["Más ases","Jan Joustra","9 ases"]]
}

galeria = {"titulo": "Sénior masculino", "fotos": [
  ["img/partido/p1.jpg","J11 · Saque en salto ante el Tren de Sóller"],
  ["img/partido/p6.jpg","J11 · Celebración tras el punto"],
  ["img/partido/p4.jpg","J11 · Ataque por la zona 4"],
  ["img/partido/p7.jpg","J11 · Piña del equipo"],
  ["img/partido/p3.jpg","J7 · Remate del dorsal 24 ante el CN Sabadell"],
  ["img/partido/p5.jpg","J7 · Remate en la red"],
  ["img/partido/p2.jpg","J7 · Saque potente"],
  ["img/partido/p8.jpg","J7 · Ataque desde zaguera"]]}


# Instagram @voleibolmundet: carteles de resultado de cada partido (posts de resultados del club)
IG = "https://www.instagram.com/voleibolmundet/"
instagram = {"cuenta": "voleibolmundet", "url": IG,
 "nota": "Carteles de resultado publicados por el club en Instagram, de la J1 a la J11 del masculino y los partidos del femenino A de esas semanas. Todos están en Resultados.",
 "jornadas": [
  {"finde": "2026-12-12", "titulo": "Fin de semana del 12–13 dic", "post": IG+"p/DhEZrlEgps7/", "partidos": [
    {"id":"sm-j11","equipo":"SM","j":11,"img":"img/ig/sm-j11.jpg","res":[3,0],"local":True,"rival":"CVS Tren de Sóller",
     "resumen":"Victoria 3–0 ante un rival que fue a menos en cada set. El bloqueo y la defensa en los inicios de set abrieron distancia, y el equipo cierra la primera vuelta segundo."},
    {"id":"sf-monjos","equipo":"SFA","img":"img/ig/sf-monjos.jpg","res":[1,3],"local":True,"rival":"CV Monjos",
     "resumen":"Derrota 1–3 en casa en un partido irregular, sobre todo en el K1 (recepción y primer ataque). Toca seguir trabajando."}]},
  {"finde": "2026-12-06", "titulo": "Fin de semana del 5–6 dic", "post": IG+"p/Dg0VlgTCyzk/", "partidos": [
    {"id":"sm-j10","equipo":"SM","j":10,"img":"img/ig/sm-j10.jpg","res":[3,0],"local":False,"rival":"CV Manacor",
     "resumen":"Victoria clara a domicilio en Manacor: partido serio y completo, con buena defensa, ataque decidido y sin dejar que el rival cogiera ritmo."}]},
  {"finde": "2026-11-28", "titulo": "Fin de semana del 28–29 nov", "post": IG+"p/Dgf0oRmAua1/", "partidos": [
    {"id":"sm-j9","equipo":"SM","j":9,"img":"img/ig/sm-j9.jpg","res":[0,3],"local":True,"rival":"Kizuna Vòlei Manresa",
     "resumen":"Segunda derrota seguida. Un arranque flojo en recepción en el primer set marcó el partido. Las lesiones pesan, pero lo sumado en la primera vuelta da margen en la tabla."},
    {"id":"sf-lleida","equipo":"SFA","img":"img/ig/sf-lleida.jpg","res":[0,3],"local":True,"rival":"Cecell Lleida","sets":["23-25","24-26","26-28"],
     "resumen":"Derrota ante las líderes invictas en un partido muy igualado: los tres sets se decidieron por dos puntos."}]},
  {"finde": "2026-11-22", "titulo": "Fin de semana del 21–22 nov", "post": IG+"p/DgLpltJArRk/", "partidos": [
    {"id":"sm-j8","equipo":"SM","j":8,"img":"img/ig/sm-j8.jpg","res":[2,3],"local":False,"rival":"Club Vòlei Arcs",
     "resumen":"Derrota en el tie-break en un mal partido, marcado por las bajas, las lesiones y poca intensidad desde el inicio."},
    {"id":"sf-arcs","equipo":"SFA","img":"img/ig/sf-arcs.jpg","res":[3,1],"local":True,"rival":"Volei Els Arcs",
     "resumen":"Victoria 3–1: dominio en los dos primeros sets, las visitantes apretaron en el tercero y se cerró en el cuarto. Quinta victoria seguida."}]},
 {"finde": "2026-11-14", "titulo": "Fin de semana del 14–15 nov", "post": IG+"p/Df8SQY-gsAg/", "partidos": [
    {"id":"sm-j7","equipo":"SM","j":7,"img":"img/ig/sm-j7.jpg","res":[3,1],"local":True,"rival":"Club Natació Sabadell",
     "resumen":"Tres puntos ante el colista que meten al equipo en la parte alta, aunque sin el nivel de las últimas jornadas: se escaparon ventajas de hasta 8 puntos que dejaron entrar al rival en el partido."},
    {"id":"sf-vilassar","equipo":"SFA","img":"img/ig/sf-vilassar.jpg","res":[3,0],"local":True,"rival":"Vòlei Vilassar",
     "resumen":"Victoria 3–0 en un partido muy controlado. Cuarta victoria seguida y el equipo entra en puestos de promoción."}]},
  {"finde": "2026-11-07", "titulo": "Fin de semana del 7–8 nov", "post": IG+"p/DfmmvHJDmv8/", "partidos": [
    {"id":"sm-j6","equipo":"SM","j":6,"img":"img/ig/sm-j6.jpg","res":[3,1],"local":False,"rival":"CV Sant Martí Paltroneto",
     "resumen":"Victoria a domicilio en el derbi de la ciudad, con el partido controlado de principio a fin, aunque algunas desconexiones complicaron finales de set que estaban encarrilados."},
    {"id":"sf-barbera","equipo":"SFA","img":"img/ig/sf-barbera.jpg","res":[3,1],"local":True,"rival":"CV Barberà",
     "resumen":"Victoria 3–1. Sigue la buena racha y se nota la mejora como equipo."}]},
  {"finde": "2026-11-01", "titulo": "Fin de semana del 31 oct–1 nov", "post": IG+"p/DfWeyWxAjbP/", "partidos": [
    {"id":"sm-j5","equipo":"SM","j":5,"img":"img/ig/sm-j5.jpg","res":[3,1],"local":True,"rival":"Vikings Volei Prat",
     "resumen":"Victoria ante uno de los líderes. Los dos primeros sets cayeron por la mínima, el tercero fue para el rival y el bloqueo cerró el cuarto con un 25–11."},
    {"id":"sf-esplugues","equipo":"SFA","img":"img/ig/sf-esplugues.jpg","res":[3,2],"local":False,"rival":"CV Esplugues",
     "resumen":"Remontada a domicilio: de 2–0 en contra a 3–2. La dinámica que hace falta para entrar en el grupo de promoción."}]},
  {"finde": "2026-10-24", "titulo": "Fin de semana del 24–25 oct", "post": IG+"p/DfDpn4IgowQ/", "partidos": [
    {"id":"sm-j4","equipo":"SM","j":4,"img":"img/ig/sm-j4.jpg","res":[3,1],"local":False,"rival":"Club Vòlei Olot",
     "resumen":"Tres puntos en un desplazamiento difícil. Tras ceder el primer set por la mínima, el saque y el bloqueo-defensa dieron el control del partido."},
    {"id":"sf-santesteve","equipo":"SFA","img":"img/ig/sf-santesteve.jpg","res":[3,0],"local":True,"rival":"Fakoy Sant Esteve",
     "resumen":"Primera victoria de la temporada, 3–0, y primeros puntos en la clasificación."}]},
  {"finde": "2026-10-17", "titulo": "Fin de semana del 17–18 oct", "post": IG+"p/DexRMVOggsw/", "partidos": [
    {"id":"sm-j3","equipo":"SM","j":3,"img":"img/ig/sm-j3.jpg","res":[3,1],"local":True,"rival":"CV Barberà",
     "resumen":"Remontada tras un primer set en el que el saque rival hizo mucho daño. Desde el segundo, el saque y el bloqueo marcaron el ritmo, con la ayuda de los júniors."},
    {"id":"sf-monjos-ida","equipo":"SFA","img":"img/ig/sf-monjos-ida.jpg","res":[0,3],"local":False,"rival":"CV Els Monjos",
     "resumen":"Derrota 3–0 tras un mal inicio. Hay mucho trabajo por delante, pero los ánimos siguen arriba."}]},
  {"finde": "2026-10-11", "titulo": "Fin de semana del 10–11 oct", "post": IG+"p/DefXy5iAtPU/", "partidos": [
    {"id":"sm-j2","equipo":"SM","j":2,"img":"img/ig/sm-j2.jpg","res":[3,2],"local":False,"rival":"Hidropres CEVL'H",
     "resumen":"Primera victoria en el regreso a Primera Nacional, en un partido agónico que se decidió en el quinto set por pequeños detalles."},
    {"id":"sf-lleida-ida","equipo":"SFA","img":"img/ig/sf-lleida-ida.jpg","res":[1,3],"local":False,"rival":"Cecell Lleida",
     "resumen":"Derrota ante un rival superior que impuso su ritmo; no se aprovecharon sus momentos más bajos."},
    {"id":"sf-arcs-ida","equipo":"SFA","img":"img/ig/sf-arcs-ida.jpg","res":[0,3],"local":False,"rival":"Volei Els Arcs",
     "resumen":"Partido flojo: faltó controlar el error y apretar con el saque, como exige la categoría."}]},
  {"finde": "2026-10-03", "titulo": "Fin de semana del 3–4 oct", "post": IG+"p/DeMgTX8gp6w/", "partidos": [
    {"id":"sm-j1","equipo":"SM","j":1,"img":"img/ig/sm-j1.jpg","res":[1,3],"local":True,"rival":"Club Voleibol Eivissa",
     "resumen":"Debut en Primera Nacional ante un rival con mucha experiencia. Mundet fue por delante en todos los sets, pero la defensa rival y los errores propios dieron la victoria al Eivissa."}]},
 ]}
for jj in instagram["jornadas"]:
    for m in jj["partidos"]:
        if m["equipo"] == "SM":
            calendario[m["j"]-1]["ig"] = m["id"]

# Plantilla: hoja "Resumen temporada" (acumulado de los partidos con estadística)
plantilla = [
 # dorsal, nombre, posicion, sets, stats
 (10, "Nicolas Santin", "Colocador", 24, [["Asistencias","208"],["% asistencia","43%"],["Bloqueos","9"]]),
 (8,  "Caf",            "Colocador", 4,  [["Asistencias","6"],["% asistencia","46%"],["Ases","1"]]),
 (73, "Miquel Ortega",  "Colocador", 2,  []),
 (7,  "Jan Joustra",    "Receptor",  24, [["Puntos","104"],["Eficacia ataque","24%"],["Ases","9"]]),
 (4,  "Richard",        "Receptor",  18, [["Puntos","39"],["Eficacia ataque","27%"],["Recepción +","70%"]]),
 (9,  "Dario Sanchez",  "Receptor",  12, [["Puntos","20"],["Eficacia ataque","24%"],["Recepción +","67%"]]),
 (23, "Izan",           "Receptor",  1,  [["Puntos","1"],["Ases","1"]]),
 (24, "Sergio Ares",    "Opuesto",   23, [["Puntos","56"],["Eficacia ataque","22%"],["Defensa +","70%"]]),
 (19, "Nicolau Joustra","Central",   24, [["Puntos","90"],["Bloqueos","38"],["Eficacia ataque","54%"]]),
 (12, "Leo Oreo",       "Central",   16, [["Puntos","25"],["Bloqueos","8"],["Ases","4"]]),
 (11, "Vidal Martinez", "Central",   13, [["Puntos","23"],["Bloqueos","10"],["Eficacia ataque","27%"]]),
 (5,  "Miguel Alcañiz", "Líbero",    21, [["Recepciones","118"],["Recepción +","71%"],["Defensas","72"]]),
 (13, "Albert Reverte", "Líbero",    5,  [["Recepciones","7"],["Recepción +","57%"],["Defensas","8"]]),
]
plantilla = [dict(dorsal=d, nombre=n, pos=p, sets=st, stats=x) for d, n, p, st, x in plantilla]


# YouTube: directos del sénior masculino y vídeos resubidos (canal @CVMundet)
YT = "https://www.youtube.com/@CVMundet"
_yt = [  # (jornada, id, tipo, duración, título)
 (1,  "_eDRbI6z5yY", "Directo", "1:26:14", "CV Mundet vs CV Eivissa"),
 (2,  "xwO_w0zTnTw", "Partido", "37:55",   "Hospitalet vs Mundet / J2"),
 (3,  "vmt_ldzPI4g", "Directo", "1:25:06", "Mundet vs Barberà 1a Nacional"),
 (3,  "mhVAzsc5GGY", "Partido", "26:49",   "Mundet vs Barberà | J3"),
 (4,  "JXSwZpW0F2k", "Partido", "29:46",   "Olot vs Mundet | J4"),
 (5,  "86_bv2SP55M", "Directo", "2:36:54", "CV Mundet vs Vikings el Prat"),
 (9,  "ZpVPlJ4gju0", "Directo", "1:41:09", "CV Mundet vs CV Manresa"),
]
for _j, _id, _t, _d, _ti in _yt:
    calendario[_j-1].setdefault("yt", []).append(dict(id=_id, tipo=_t, dur=_d, titulo=_ti))
youtube = {
  "canal": YT, "handle": "@CVMundet", "suscriptores": 147, "videos": 145,
  "directo_url": YT + "/live",
  # Para forzar el aviso de directo (por ejemplo, en un partido fuera): "activo": true
  "directo": {"activo": False, "titulo": "", "url": ""},
  "nota": "Retransmitimos en directo los partidos en casa del sénior masculino y después los resubimos en el canal.",
  "recientes": [
    dict(id="mUIU8IM8Efk", tipo="Vlog", dur="3:56", titulo="Un dia sent dives a Mallorca"),
    dict(id="ZpVPlJ4gju0", tipo="Directo", dur="1:41:09", titulo="CV Mundet vs CV Manresa", j=9),
    dict(id="JXSwZpW0F2k", tipo="Partido", dur="29:46", titulo="Olot vs Mundet | J4", j=4),
    dict(id="86_bv2SP55M", tipo="Directo", dur="2:36:54", titulo="CV Mundet vs Vikings el Prat", j=5),
  ],
}

data = {
  "nota": "Datos reales del sénior masculino (hojas de estadística y calendario de liga en Drive) y crónicas del femenino A a partir de los posts del club en Instagram. Para actualizar: añadir el resultado y la crónica de cada nueva jornada.",
  "actualizado": "2026-12-20",
  "equipo": "Sénior masculino",
  "temporada": temporada,
  "calendario": calendario,
  "cronicas": cronicas,
  "cantera": cantera,
  "galeria": galeria,
  "instagram": instagram,
  "youtube": youtube,
  "plantilla": plantilla,
  "plantilla_nota": "Sets jugados y números acumulados en los partidos con hoja de estadística (J2, J3, J5, J7, J10 y J11).",
}
json.dump(data, open(OUT, "w"), ensure_ascii=False, indent=1)
print("ok", len(calendario), len(cronicas))
