# Traducció al català de data.json (make_ca.py genera site/data.ca.json).
# STR: cadenes exactes (castellà -> català) que es canvien allà on apareguin.
# CRON: per a cada crònica (id), els camps de text en català. Una crònica nova sense entrada aquí surt en castellà i l'script avisa.
# Noms propis (rivals, pavellons, jugadors) i títols de YouTube no es tradueixen.

STR = {
# general
"Sénior masculino": "Sènior masculí", "Sénior femenino": "Sènior femení", "Sénior femenino A": "Sènior femení A",
"Primera Nacional": "Primera Nacional",
"Medias de los partidos con hoja de estadística (jornadas 2, 3, 5, 7, 10 y 11).": "Mitjanes dels partits amb full d’estadística (jornades 2, 3, 5, 7, 10 i 11).",
"Recepción positiva": "Recepció positiva", "Bloqueos por partido": "Blocs per partit", "Eficacia en ataque": "Eficàcia en atac",
"Máximo anotador": "Màxim anotador", "Mejor atacante": "Millor atacant", "Rey del bloqueo": "Rei del bloc", "Mejor receptor": "Millor receptor",
"Mejor defensa": "Millor defensa", "Más ases": "Més asos", "Puntos por partido": "Punts per partit", "Saque directo": "Servei directe",
"104 puntos": "104 punts", "54% de eficacia": "54% d’eficàcia", "38 puntos de bloqueo": "38 punts de bloc", "71% positiva": "71% positiva",
"70% positiva": "70% positiva", "9 ases": "9 asos",
"Medias de los partidos con hoja de estadística (jornadas 2, 3, 5, 7, 10, 11 y 12).": "Mitjanes dels partits amb full d’estadística (jornades 2, 3, 5, 7, 10, 11 i 12).",
"132 puntos": "132 punts", "51% de eficacia": "51% d’eficàcia", "41 puntos de bloqueo": "41 punts de bloc", "73% positiva": "73% positiva",
"68% positiva": "68% positiva", "11 ases": "11 asos",
"Sets jugados y números acumulados en los partidos con hoja de estadística (J2, J3, J5, J7, J10, J11 y J12).": "Sets jugats i números acumulats als partits amb full d’estadística (J2, J3, J5, J7, J10, J11 i J12).",
"Jornada 12": "Jornada 12", "Puntos de Jan Joustra": "Punts de Jan Joustra", "Tie-break": "Tie-break",
# calendari
"Pabellón Julio Méndez": "Pavelló Julio Méndez", "CN Sabadell · Les Naus, pab. 3": "CN Sabadell · Les Naus, pav. 3",
"Directo": "Directe", "Partido": "Partit", "Resumen": "Resum",
# planter
"Resultados de los equipos base sacados de los posts semanales del club en Instagram (texto y carteles). Sin nombres de jugadores menores.":
  "Resultats dels equips de base extrets dels posts setmanals del club a Instagram (text i cartells). Sense noms de jugadors menors.",
"Sénior femenino B": "Sènior femení B", "Sénior masculino B": "Sènior masculí B", "Liga catalana": "Lliga catalana",
"Júnior masculino": "Júnior masculí", "Júnior femenino": "Júnior femení", "Juvenil masculino": "Juvenil masculí", "Juvenil femenino": "Juvenil femení",
"Cadete masculino": "Cadet masculí", "Cadete femenino": "Cadet femení", "Juvenil mixto": "Juvenil mixt", "Cadete-juvenil": "Cadet-juvenil",
"Cadete juvenil": "Cadet juvenil", "Infantil mixto": "Infantil mixt", "Alevín mixto": "Aleví mixt", "Preinfantil": "Preinfantil",
"Juvenil femenino escolar": "Juvenil femení escolar", "Cadete femenino escolar": "Cadet femení escolar",
"2a División": "2a Divisió", "3a División": "3a Divisió", "4a División": "4a Divisió", "1a División": "1a Divisió",
"Federado": "Federat", "Escolar": "Escolar",
"12–13 dic": "12–13 des", "5–6 dic": "5–6 des",
"Remontada y victoria a domicilio ante un rival muy fuerte, peleando hasta el último punto.": "Remuntada i victòria a fora contra un rival molt fort, lluitant fins a l’últim punt.",
"El resultado no acompañó, pero el nivel de juego mejora semana a semana.": "El resultat no va acompanyar, però el nivell de joc millora setmana rere setmana.",
"Tres puntos en casa para seguir creciendo en esta primera fase.": "Tres punts a casa per continuar creixent en aquesta primera fase.",
"Victoria que rompe la mala racha.": "Victòria que trenca la mala ratxa.",
"Gran segundo set ante un rival muy ordenado en defensa; el marcador no refleja el buen juego.": "Gran segon set contra un rival molt ordenat en defensa; el marcador no reflecteix el bon joc.",
"Sets muy ajustados: el equipo compitió hasta el último punto.": "Sets molt ajustats: l’equip va competir fins a l’últim punt.",
"Tres puntos fuera que mantienen al equipo líder.": "Tres punts a fora que mantenen l’equip líder.",
"Derrota por la mínima tras un partido muy bien jugado: la victoria está cerca.": "Derrota per la mínima després d’un partit molt ben jugat: la victòria és a prop.",
"Buen ataque y muchos rallies largos ante un rival muy acertado en defensa.": "Bon atac i molts intercanvis llargs contra un rival molt encertat en defensa.",
"Tercera victoria del equipo.": "Tercera victòria de l’equip.",
"Se escapa el tie-break por detalles ante un rival muy contundente.": "S’escapa el tie-break per detalls contra un rival molt contundent.",
"Gran inicio de partido; el tie-break se decidió por muy poco.": "Gran inici de partit; el tie-break es va decidir per molt poc.",
"Otro 1–2 ajustado y unos ánimos que se oyeron como nunca.": "Un altre 1–2 ajustat i uns ànims que es van sentir com mai.",
"Reacción para ganar el tercer set; mucho que aprender para volver más fuertes.": "Reacció per guanyar el tercer set; molt per aprendre per tornar més forts.",
"Primer set muy igualado ante un rival con mucha actitud.": "Primer set molt igualat contra un rival amb molta actitud.",
"Otro set ganado y un equipo cada vez más tranquilo con la pelota.": "Un altre set guanyat i un equip cada cop més tranquil amb la pilota.",
"Victoria cómoda y trabajada para seguir entre las cuatro primeras.": "Victòria còmoda i treballada per continuar entre les quatre primeres.",
"Partido muy disputado ante un rival potente y con experiencia.": "Partit molt disputat contra un rival potent i amb experiència.",
"Un set ganado y cada vez más pelotas que pasan la red.": "Un set guanyat i cada cop més pilotes que passen la xarxa.",
"Tres puntos importantes fuera de casa: el equipo marca su estilo de juego.": "Tres punts importants fora de casa: l’equip marca el seu estil de joc.",
"Victoria en el tie-break tras un partido de idas y venidas.": "Victòria al tie-break després d’un partit d’anades i tornades.",
"Segunda victoria seguida, remontando tras perder el primer set.": "Segona victòria seguida, remuntant després de perdre el primer set.",
"Un tercer set muy sólido; queda pulir detalles y ganar regularidad.": "Un tercer set molt sòlid; cal polir detalls i guanyar regularitat.",
"Partido muy completo, imponiendo el ritmo desde el inicio.": "Partit molt complet, imposant el ritme des de l’inici.",
"Para muchos, el primer partido de su vida. ¡Y con un set ganado!": "Per a molts, el primer partit de la seva vida. I amb un set guanyat!",
"Segunda victoria, dando la vuelta al partido.": "Segona victòria, girant el partit.",
"Debut con un set ganado y mucho espíritu de lucha.": "Debut amb un set guanyat i molt esperit de lluita.",
"Remontada hasta el tie-break en un partido muy disputado.": "Remuntada fins al tie-break en un partit molt disputat.",
# galeria
"J11 · Saque en salto ante el Tren de Sóller": "J11 · Servei en salt contra el Tren de Sóller",
"J11 · Celebración tras el punto": "J11 · Celebració després del punt", "J11 · Ataque por la zona 4": "J11 · Atac per la zona 4",
"J11 · Piña del equipo": "J11 · Pinya de l’equip", "J7 · Remate del dorsal 24 ante el CN Sabadell": "J7 · Rematada del dorsal 24 contra el CN Sabadell",
"J7 · Remate en la red": "J7 · Rematada a la xarxa", "J7 · Saque potente": "J7 · Servei potent", "J7 · Ataque desde zaguera": "J7 · Atac des de la zona de darrere",
# instagram
"Carteles de resultado publicados por el club en Instagram, de la J1 a la J11 del masculino y los partidos del femenino A de esas semanas. Todos están en Resultados.":
  "Cartells de resultat publicats pel club a Instagram, de la J1 a la J11 del masculí i els partits del femení A d’aquelles setmanes. Tots són a Resultats.",
"Fin de semana del 12–13 dic": "Cap de setmana del 12–13 des", "Fin de semana del 5–6 dic": "Cap de setmana del 5–6 des",
"Fin de semana del 28–29 nov": "Cap de setmana del 28–29 nov", "Fin de semana del 21–22 nov": "Cap de setmana del 21–22 nov",
"Fin de semana del 14–15 nov": "Cap de setmana del 14–15 nov", "Fin de semana del 7–8 nov": "Cap de setmana del 7–8 nov",
"Fin de semana del 31 oct–1 nov": "Cap de setmana del 31 oct–1 nov", "Fin de semana del 24–25 oct": "Cap de setmana del 24–25 oct",
"Fin de semana del 17–18 oct": "Cap de setmana del 17–18 oct", "Fin de semana del 10–11 oct": "Cap de setmana del 10–11 oct",
"Fin de semana del 3–4 oct": "Cap de setmana del 3–4 oct",
"Victoria 3–0 ante un rival que fue a menos en cada set. El bloqueo y la defensa en los inicios de set abrieron distancia, y el equipo cierra la primera vuelta segundo.":
  "Victòria 3–0 contra un rival que va anar a menys a cada set. El bloc i la defensa als inicis de set van obrir distància, i l’equip tanca la primera volta segon.",
"Derrota 1–3 en casa en un partido irregular, sobre todo en el K1 (recepción y primer ataque). Toca seguir trabajando.":
  "Derrota 1–3 a casa en un partit irregular, sobretot en el K1 (recepció i primer atac). Toca continuar treballant.",
"Victoria clara a domicilio en Manacor: partido serio y completo, con buena defensa, ataque decidido y sin dejar que el rival cogiera ritmo.":
  "Victòria clara a fora a Manacor: partit seriós i complet, amb bona defensa, atac decidit i sense deixar que el rival agafés ritme.",
"Segunda derrota seguida. Un arranque flojo en recepción en el primer set marcó el partido. Las lesiones pesan, pero lo sumado en la primera vuelta da margen en la tabla.":
  "Segona derrota seguida. Un inici fluix en recepció al primer set va marcar el partit. Les lesions pesen, però el que s’ha sumat a la primera volta dona marge a la classificació.",
"Derrota ante las líderes invictas en un partido muy igualado: los tres sets se decidieron por dos puntos.":
  "Derrota contra les líders invictes en un partit molt igualat: els tres sets es van decidir per dos punts.",
"Derrota en el tie-break en un mal partido, marcado por las bajas, las lesiones y poca intensidad desde el inicio.":
  "Derrota al tie-break en un mal partit, marcat per les baixes, les lesions i poca intensitat des de l’inici.",
"Victoria 3–1: dominio en los dos primeros sets, las visitantes apretaron en el tercero y se cerró en el cuarto. Quinta victoria seguida.":
  "Victòria 3–1: domini als dos primers sets, les visitants van apretar al tercer i es va tancar al quart. Cinquena victòria seguida.",
"Tres puntos ante el colista que meten al equipo en la parte alta, aunque sin el nivel de las últimas jornadas: se escaparon ventajas de hasta 8 puntos que dejaron entrar al rival en el partido.":
  "Tres punts contra el cuer que posen l’equip a la part alta, tot i que sense el nivell de les últimes jornades: es van escapar avantatges de fins a 8 punts que van deixar entrar el rival al partit.",
"Victoria 3–0 en un partido muy controlado. Cuarta victoria seguida y el equipo entra en puestos de promoción.":
  "Victòria 3–0 en un partit molt controlat. Quarta victòria seguida i l’equip entra en llocs de promoció.",
"Victoria a domicilio en el derbi de la ciudad, con el partido controlado de principio a fin, aunque algunas desconexiones complicaron finales de set que estaban encarrilados.":
  "Victòria a fora al derbi de la ciutat, amb el partit controlat de principi a fi, tot i que algunes desconnexions van complicar finals de set que estaven encarrilats.",
"Victoria 3–1. Sigue la buena racha y se nota la mejora como equipo.": "Victòria 3–1. Continua la bona ratxa i es nota la millora com a equip.",
"Victoria ante uno de los líderes. Los dos primeros sets cayeron por la mínima, el tercero fue para el rival y el bloqueo cerró el cuarto con un 25–11.":
  "Victòria contra un dels líders. Els dos primers sets van caure per la mínima, el tercer va ser per al rival i el bloc va tancar el quart amb un 25–11.",
"Remontada a domicilio: de 2–0 en contra a 3–2. La dinámica que hace falta para entrar en el grupo de promoción.":
  "Remuntada a fora: de 2–0 en contra a 3–2. La dinàmica que cal per entrar al grup de promoció.",
"Tres puntos en un desplazamiento difícil. Tras ceder el primer set por la mínima, el saque y el bloqueo-defensa dieron el control del partido.":
  "Tres punts en un desplaçament difícil. Després de cedir el primer set per la mínima, el servei i el bloc-defensa van donar el control del partit.",
"Primera victoria de la temporada, 3–0, y primeros puntos en la clasificación.": "Primera victòria de la temporada, 3–0, i primers punts a la classificació.",
"Remontada tras un primer set en el que el saque rival hizo mucho daño. Desde el segundo, el saque y el bloqueo marcaron el ritmo, con la ayuda de los júniors.":
  "Remuntada després d’un primer set en què el servei rival va fer molt de mal. Des del segon, el servei i el bloc van marcar el ritme, amb l’ajuda dels júniors.",
"Derrota 3–0 tras un mal inicio. Hay mucho trabajo por delante, pero los ánimos siguen arriba.": "Derrota 3–0 després d’un mal inici. Hi ha molta feina per endavant, però els ànims continuen amunt.",
"Primera victoria en el regreso a Primera Nacional, en un partido agónico que se decidió en el quinto set por pequeños detalles.":
  "Primera victòria en el retorn a Primera Nacional, en un partit agònic que es va decidir al cinquè set per petits detalls.",
"Derrota ante un rival superior que impuso su ritmo; no se aprovecharon sus momentos más bajos.": "Derrota contra un rival superior que va imposar el seu ritme; no es van aprofitar els seus moments més baixos.",
"Partido flojo: faltó controlar el error y apretar con el saque, como exige la categoría.": "Partit fluix: va faltar controlar l’error i apretar amb el servei, com exigeix la categoria.",
"Debut en Primera Nacional ante un rival con mucha experiencia. Mundet fue por delante en todos los sets, pero la defensa rival y los errores propios dieron la victoria al Eivissa.":
  "Debut a Primera Nacional contra un rival amb molta experiència. Mundet va anar per davant a tots els sets, però la defensa rival i els errors propis van donar la victòria a l’Eivissa.",
# youtube
"Retransmitimos en directo los partidos en casa del sénior masculino y después los resubimos en el canal.": "Retransmetem en directe els partits a casa del sènior masculí i després els tornem a penjar al canal.",
# plantilla
"Colocador": "Col·locador", "Opuesto": "Oposat", "Receptor": "Receptor", "Central": "Central", "Líbero": "Líbero",
"Asistencias": "Assistències", "% asistencia": "% assistència", "Bloqueos": "Blocs", "Eficacia ataque": "Eficàcia atac",
"Recepción +": "Recepció +", "Defensa +": "Defensa +", "Recepciones": "Recepcions", "Defensas": "Defenses", "Puntos": "Punts",
"Ataques": "Atacs", "Ases": "Asos", "Saques": "Serveis", "Errores": "Errors",
"Sets jugados y números acumulados en los partidos con hoja de estadística (J2, J3, J5, J7, J10 y J11).": "Sets jugats i números acumulats als partits amb full d’estadística (J2, J3, J5, J7, J10 i J11).",
"Datos reales del sénior masculino (hojas de estadística y calendario de liga en Drive) y crónicas del femenino A a partir de los posts del club en Instagram. Para actualizar: añadir el resultado y la crónica de cada nueva jornada.":
  "Dades reals del sènior masculí (fulls d’estadística i calendari de lliga a Drive) i cròniques del femení A a partir dels posts del club a Instagram.",
# cròniques: valors repetits
"Equipo A · 1a División": "Equip A · 1a Divisió",
"Sets": "Sets", "Balance": "Balanç", "Racha": "Ratxa", "Puntos de bloqueo": "Punts de bloc", "Break sacando": "Break servint",
"Errores propios": "Errors propis", "Side-out": "Side-out", "Puntos regalados por el rival": "Punts regalats pel rival",
"Derrotas seguidas": "Derrotes seguides", "Victorias seguidas": "Victòries seguides", "Punto sumado": "Punt sumat", "Remontada": "Remuntada",
"desde 0–2": "des de 0–2", "Primera victoria": "Primera victòria", "Categoría": "Categoria", "Ases": "Asos",
"2 derrotas": "2 derrotes", "5 victorias": "5 victòries", "3 victorias": "3 victòries",
"fin de semana del 12–13 dic": "cap de setmana del 12–13 des", "fin de semana del 28–29 nov": "cap de setmana del 28–29 nov",
"fin de semana del 21–22 nov": "cap de setmana del 21–22 nov", "fin de semana del 14–15 nov": "cap de setmana del 14–15 nov",
"fin de semana del 7–8 nov": "cap de setmana del 7–8 nov", "fin de semana del 31 oct–1 nov": "cap de setmana del 31 oct–1 nov",
"fin de semana del 24–25 oct": "cap de setmana del 24–25 oct", "fin de semana del 17–18 oct": "cap de setmana del 17–18 oct",
"principios de octubre": "principis d’octubre",
}

CRON = {
"sm-j12": dict(
 titulo="Revenja a Eivissa: 3–2 patint fins al tie-break",
 entradilla="L’equip que ens va guanyar a l’estrena va caure a la seva pista. Jan Joustra va signar 28 punts i Mundet va guanyar el cinquè set 15-13 amb dos punts menys en el total.",
 texto=["El sènior masculí va obrir la segona volta amb una victòria de les que valen doble: 3–2 a la pista del Club Voleibol Eivissa (25-22, 25-21, 16-25, 20-25, 15-13), el rival que l’havia guanyat 1–3 al primer partit de la temporada. Tercera victòria seguida, i això que en el total de punts l’Eivissa en va sumar més: 106 a 101.",
  "El segon set resumeix el partit. Amb 3-4 al marcador, l’Eivissa va encadenar nou punts seguits fins al 3-13. Mundet no es va rendir, va remuntar punt a punt i es va endur el set 25-21 per posar-se 2–0.",
  "El rival va reaccionar al tercer i al quart (16-25 i 20-25) i el partit se’n va anar al tie-break, que Mundet va tancar 15-13.",
  "Jan Joustra va ser el gran protagonista amb 28 punts: 23 en atac, 3 de bloc i 2 asos. Nicolau Joustra en va sumar 17, amb el millor atac de l’equip (40% d’eficàcia), Sergio Ares 12 i Vidal Martinez 10, quatre d’ells de bloc.",
  "El bloc va tornar a marcar diferències, amb 14 punts, i la recepció va respondre: 73% positiva, amb un 84% de Miguel Alcañiz en 25 recepcions. Amb Caf a pista després d’entrar de canvi, el parcial va ser de 22–11.",
  "La cara menys bona van ser els errors: 51 de propis, gairebé el doble de la mitjana, i un 20% d’eficàcia en atac. Guanyar així, a fora i contra un rival que ja ens havia vençut, diu molt del caràcter de l’equip."],
 analista={"bien":["El bloc suma punts: 14 al partit, una arma diferencial a la categoria.",
   "La recepció aguanta fins i tot en un partit llarg: 73% positiva, amb Miguel Alcañiz al 84%.",
   "Caf entra i suma: amb ell a pista després del canvi l’equip va guanyar 22–11. És un recurs que funciona."],
  "mejorar":["Tallar abans les ratxes: n’encaixem 12 de tres o més punts seguits i només en fem 7. Temps mort al segon punt seguit en contra.",
   "Baixar els errors propis (51) i pujar l’eficàcia en atac (20%, davant del 28% de mitjana).",
   "La rotació 4 és la que més costa (9–14): revisar el servei i l’organització de bloc i defensa en aquesta rotació."]}),
"sm-j11": dict(
 titulo="Un mur al Carmel: 3–0 al Tren de Sóller",
 entradilla="Dotze punts de bloc, la millor recepció del curs i només 57 punts cedits. Mundet tanca la primera volta amb la seva vuitena victòria.",
 texto=["El sènior masculí va acomiadar la primera volta a casa amb un partit molt seriós contra el CVS Tren de Sóller: 3–0 (25-19, 25-20, 25-18) i 75 punts a 57. Va ser la segona victòria seguida sense cedir cap set, després de la de Manacor.",
  "La base va ser la recepció. L’equip va rebre en positiu el 72% dels serveis del rival, cinc punts per sobre de la seva mitjana, i Miguel Alcañiz va signar un partit gairebé perfecte a la línia de passada: 92% positiva en 25 recepcions. Amb la pilota a la mà del col·locador, el side-out va arribar al 66%.",
  "A dalt va manar Nicolau Joustra. El central va acabar amb 15 punts, 7 en atac amb un 54% d’eficàcia i ni més ni menys que 8 blocs, la meitat dels 12 que va sumar l’equip. Jan Joustra (14 punts i 2 asos) i Leo Oreo (10) van completar el trio de davant, i Sergio Ares va aportar 8 punts sense cap error en atac.",
  "L’únic ensurt va arribar al primer set, quan el Tren de Sóller va encadenar sis punts seguits per passar del 6-4 al 6-10. Mundet no es va descompondre: després dels seus propis errors va recuperar el servei el 74% de les vegades, i el set va acabar 25-19.",
  "Des del servei també es va notar el pas endavant: 50% de break, per sobre de la mitjana del curs, amb 4 asos i 8 errors en 74 serveis. I l’equip va baixar a 24 errors propis, per sota dels 28 que feia de mitjana."],
 analista={"bien":["El bloc continua sent una arma diferencial a la categoria.","La recepció sosté el joc: amb bona passada, gairebé la meitat de les col·locacions acaben en punt.","El servei en potència rendeix: amb ell es va guanyar el 65% dels punts, davant del 45% del flotant."],
  "mejorar":["Tallar abans les ratxes en contra, demanant el temps mort a la segona o tercera pilota perduda.","El contraatac baixa al 19% d’eficàcia: cal castigar més la segona oportunitat.","Recuperar el percentatge d’assistència (36%, per sota del 42% de mitjana) buscant més el central, la col·locació que més acaba en punt."]}),
"sf-monjos": dict(
 titulo="Tarda irregular contra el Monjos",
 entradilla="El femení A cau 1–3 a casa en un partit d’alts i baixos, amb el K1 com a gran assignatura pendent.",
 texto=["El Monjos es va endur els tres punts de la pista de Mundet en un partit molt irregular de les locals. La fase de K1, la recepció i el primer atac, va ser la que més se’n va ressentir i la que va impedir a l’equip sostenir el seu joc.",
  "És la segona derrota seguida després de la de Lleida i l’any es tanca amb un balanç de cinc victòries i cinc derrotes. El missatge del vestidor és clar: continuar treballant per assolir els objectius de la temporada."]),
"sm-j10": dict(
 titulo="Mallorca sense despentinar-se: 3–0 a Manacor",
 entradilla="Només 17 errors propis, el mínim de la temporada, i la millor eficàcia en atac del curs per guanyar a fora sense cedir cap set.",
 texto=["Victòria d’ofici a Na Capellera. Mundet va guanyar 0–3 el CV Manacor (21-25, 20-25, 20-25) en un partit que s’explica per la netedat: 17 errors propis, gairebé la meitat que la seva mitjana fins aleshores (30,6), davant de 33 punts regalats pel rival, onze per set.",
  "En atac l’equip va donar la seva millor versió del curs fins aquell dia: 37% d’eficàcia, amb 28 punts i només 5 errors o blocs en 62 atacs. Jan Joustra va ser el màxim anotador amb 15 punts, i Richard l’atacant més eficaç (47%, 8 punts en 15 atacs).",
  "No va ser una tarda fàcil en recepció: 55% positiva, amb la zona 5 com a focus de problemes. Tot i així, el side-out va arribar al 74% perquè la primera pilota es va tancar bé: el 46% de les recepcions que van acabar en atac es van convertir en punt directe.",
  "El bloc va tornar a sumar (10 punts, 6 de Nicolau Joustra) i des del servei va destacar Leo Oreo, amb 2 asos i un sol error en 12 serveis. La millor fase del partit va arribar amb una rotació que va deixar un parcial de 15-9 i un 90% de side-out."],
 analista={"bien":["Partit molt net: el balanç d’errors no forçats va ser de +18.","Side-out de primera pilota molt sòlid.","El bloc continua sumant punts."],
  "mejorar":["Els finals de set: a partir del 20 només es va guanyar el 42% dels punts.","La recepció negativa surt cara: uns 5 punts perduts només per la qualitat de la passada.","Repartir el joc als moments calents, que avui van anar gairebé sempre a la mateixa mà."]}),
"sm-j9": dict(
 titulo="Les lesions passen factura contra el Manresa",
 entradilla="Segona derrota seguida del sènior masculí, que no va trobar la manera de ficar-se al partit al Carmel.",
 texto=["Un inici molt fluix en recepció al primer set va condicionar tot el que va venir després. L’equip va aconseguir estabilitzar-se, però mai no va arribar a treure el cap per girar el partit.",
  "Les lesions estan marcant molt la dinàmica del grup. Tot i així, la feina de les primeres jornades manté Mundet en una posició de la classificació que dona tranquil·litat per continuar confiant en el camí."]),
"sf-lleida": dict(
 titulo="Les líders pateixen a Mundet",
 entradilla="Derrota 0–3 contra el Cecell Lleida, invicte, en un partit en què els tres sets es van decidir per dos punts.",
 texto=["El femení A va plantar cara a les primeres classificades, encara invictes, en un partit molt disputat. Cap set es va escapar per més de dos punts: 23–25, 24–26 i 26–28.",
  "El resultat talla una ratxa de cinc victòries seguides, però el club destaca la feina que hi ha darrere i el gran paper de les jugadores. L’objectiu, continuar sumant a les properes jornades."]),
"sm-j8": dict(
 titulo="Ensopegada al tie-break d’Els Arcs",
 entradilla="Derrota 2–3 en un mal dia, amb baixes, lesions i poca intensitat des de l’inici.",
 texto=["El sènior masculí va caure al cinquè set en un partit en què mai no va trobar la seva millor versió. Les baixes i les lesions es van notar, igual que la falta d’intensitat i concentració des del primer punt.",
  "El club ho resumeix com un petit contratemps en un camí llarg: toca refer-se, revisar els errors i mirar endavant."]),
"sf-arcs": dict(
 titulo="Cinquena victòria seguida",
 entradilla="El femení A guanya 3–1 el Volei Els Arcs i arriba llançat al duel contra les líders.",
 texto=["Mundet va començar amb el marcador clarament a favor i va dominar els dos primers sets. Al tercer les visitants van saber apretar i van allargar el partit, però l’equip el va resoldre al quart.",
  "Són cinc victòries seguides, i a més la revenja del 3–0 encaixat a Els Arcs a l’inici de la temporada. El següent rival: el Cecell Lleida, líder invicte."]),
"sm-j7": dict(
 titulo="17 blocs per frenar el CN Sabadell",
 entradilla="Rècord de bloc de la temporada i el millor break del curs. El tercer set es va escapar 26-28, però Mundet el va tancar al quart.",
 texto=["El CN Sabadell es va trobar amb un mur al Carmel. Mundet va guanyar 3–1 (25-18, 25-21, 26-28, 25-20) amb 17 punts de bloc, la xifra més alta de la temporada, i un 53% de break servint, també el millor registre del curs.",
  "Nicolau Joustra va tornar a ser el jugador més determinant: 18 punts, 12 d’ells en atac amb un 63% d’eficàcia, i 6 blocs. Jan Joustra en va sumar 15 i Dario Sanchez 13, mentre que Sergio Ares va ser el millor des del servei, amb 2 asos.",
  "Els dos primers sets van ser de domini local. Al tercer el Sabadell va apretar en recepció, el side-out de Mundet va baixar (55% en el global del partit) i el set se’n va anar 26-28 en un final ajustat.",
  "La reacció va arribar des del servei i el bloc: al quart set l’equip va tornar a pressionar el rival i el va tancar 25-20. Queda com a deures una xifra alta d’errors propis (42), en un partit llarg de 188 punts."],
 analista={"bien":["Bloc diferencial: 17 punts.","Un servei que pressiona: quan el rival va rebre malament, Mundet va guanyar el 67% d’aquells punts.","Nicolau converteix gairebé tres de cada quatre pilotes que li arriben."],
  "mejorar":["Donar més pilotes al central, que només va rebre el 13% de les col·locacions.","La recepció negativa surt cara: amb mala passada, el side-out cau al 33%.","Preparar millor els temps morts perquè de debò tallin les ratxes."]}),
"sf-vilassar": dict(
 titulo="Partit controlat i llocs de promoció",
 entradilla="Victòria 3–0 contra el Vòlei Vilassar, la quarta seguida, que posa l’equip en zona de promoció.",
 texto=["El femení A va signar un partit molt controlat contra el Vilassar i no va concedir cap set.",
  "Els tres punts col·loquen l’equip en llocs de promoció i allarguen la ratxa a quatre victòries consecutives. La consigna: mantenir aquest nivell als partits que vénen."]),
"sm-j6": dict(
 titulo="Derbi de ciutat amb tres punts",
 entradilla="Victòria 3–1 a fora contra el Sant Martí Paltroneto al derbi barceloní de la categoria.",
 texto=["Partit molt lluitat pels dos equips, en què Mundet va controlar el joc des de l’inici fins al xiulet final.",
  "Les petites desconnexions continuen fent grans els rivals i van complicar finals de set que estaven encarrilats, però l’equip creix als moments decisius. Tres punts molt importants per apropar-se al primer objectiu de la temporada."]),
"sf-barbera": dict(
 titulo="La bona dinàmica continua",
 entradilla="El femení A guanya 3–1 el CV Barberà i suma la seva tercera victòria seguida.",
 texto=["Victòria 3–1 que confirma la bona dinàmica de l’equip: cada setmana el grup és més a prop del resultat que busca.",
  "Més enllà del marcador, es nota la millora a nivell d’equip respecte a l’inici de la temporada."]),
"sm-j5": dict(
 titulo="Nicolau Joustra, 10 blocs contra els Vikings",
 entradilla="Un 29-27 d’infart al segon set i un 25-11 final per tancar el partit. El central va signar 22 punts.",
 texto=["Partit de dues cares contra el Vikings Volei Prat, resolt 3–1 (25-23, 29-27, 20-25, 25-11). Els dos primers sets es van decidir a l’últim sospir, el segon després d’un llarg intercanvi de pilotes de set que va acabar 29-27.",
  "La figura va ser Nicolau Joustra: 22 punts, 12 en atac amb un 65% d’eficàcia i 10 blocs, més de la meitat dels 16 de l’equip. Jan Joustra (16) i Sergio Ares (14) el van acompanyar en atac, i Richard va sostenir la recepció amb un 87% positiva en 39 pilotes.",
  "Després del 2-0 l’atac va perdre espurna: l’eficàcia va baixar del 32% dels dos primers sets al 14% a partir del tercer, i el Prat es va endur el set 20-25. Al quart Mundet va apretar des del servei (47% de break al partit) i no va donar opció: 25-11."],
 analista={"bien":["Richard sosté la recepció (87% positiva).","El bloc suma: 16 punts.","Nicolau rendeix molt quan li arriba la pilota."],
  "mejorar":["La baixada de la segona meitat del partit: revisar atacs amb fatiga acumulada.","Repartir més el joc perquè el bloc rival no es tanqui sobre el mateix atacant.","Mesurar el servei per com rep el rival, no només pels asos."]}),
"sf-esplugues": dict(
 titulo="Remuntada a Esplugues",
 entradilla="De 2–0 en contra a 3–2: el femení A gira un partit molt exigent fora de casa.",
 texto=["El CV Esplugues va guanyar els dos primers sets i va posar el partit molt costa amunt. L’equip no es va rendir, va igualar el marcador i es va endur el tie-break.",
  "És la segona victòria seguida i, segons el club, la dinàmica que cal per assolir l’objectiu d’entrar al grup de promoció."]),
"sm-j4": dict(
 titulo="Remuntada i tres punts a Olot",
 entradilla="Després de cedir el primer set per la mínima, el servei i el bloc-defensa van donar a Mundet el control del partit.",
 texto=["Desplaçament difícil i un rival que va posar l’equip contra les cordes al principi. Mundet va tornar a sortir adormit i va deixar escapar un avantatge molt còmode al primer set, que va acabar perdent per la mínima.",
  "A partir del segon set el servei va ser molt més contundent, el bloc i la defensa es van sentir còmodes i l’equip va imposar el seu ritme per tancar el partit sense patir."]),
"sf-santesteve": dict(
 titulo="Primera victòria de la temporada",
 entradilla="El femení A estrena el seu casiller amb un 3–0 contra el Fakoy Sant Esteve.",
 texto=["Després d’un inici complicat va arribar una primera victòria merescuda, sense cedir cap set.",
  "Els primers punts a la classificació serveixen per agafar confiança. Toca continuar treballant perquè n’arribin més."]),
"sm-j3": dict(
 titulo="Remuntada d’autoritat contra el Barberà",
 entradilla="Un 0-4 de sortida i un primer set perdut. Després, tres sets de domini amb el millor side-out de la temporada.",
 texto=["L’estrena a casa a la lliga va començar torta: 0-4 de sortida i primer set per al CV Barberà (18-25). A partir d’aquí Mundet va canviar el partit i va guanyar els tres següents amb claredat: 25-18, 25-16 i 25-14.",
  "La clau va ser la recepció i la primera pilota. L’equip va rebre en positiu el 75% dels serveis i va convertir en punt directe el 58% de les recepcions que van acabar en atac. El side-out va arribar al 76%, el millor del curs.",
  "Jan Joustra va ser l’home del partit: 20 punts (15 en atac, 2 blocs i 3 asos) i un 87% de recepció positiva. Sergio Ares en va sumar 11 amb un 45% d’eficàcia i Nicolau Joustra va atacar amb un 55%. A la direcció, Nicolas Santin va repartir 30 assistències amb un 47% d’encert.",
  "Respecte a l’Hospitalet, l’equip va millorar en 9 d’11 indicadors i va baixar de 41 a 30 errors propis."],
 analista={"bien":["Side-out de primera pilota molt sòlid (58%).","Jan Joustra sosté la recepció.","La set és la pilota més rendible: 80% d’eficàcia."],
  "mejorar":["El contraatac no castiga: 15% d’eficàcia davant del 48% després de recepció.","Tenir una sortida segura preparada per tallar les ratxes en contra.","Revisar la pilota alta, la menys rendible del partit."]}),
"sf-monjos-ida": dict(
 titulo="Mal inici a Monjos",
 entradilla="Derrota 3–0 a la pista del CV Monjos.",
 texto=["L’equip va començar molt malament i no va aconseguir entrar al partit, tot i que va saber veure què fallava.",
  "Hi ha molta feina per endavant, però els ànims continuen amunt."]),
"sm-j2": dict(
 titulo="Primera victòria, al tie-break a l’Hospitalet",
 entradilla="Per sota 1–2, Mundet va aixecar el partit al Gornal. 112 a 110 en punts: el triomf més ajustat possible.",
 texto=["La primera victòria de la temporada va arribar pel camí més dur. Després de guanyar el primer set 27-25, Mundet va perdre els dos següents (23-25 i 22-25) i es va veure contra les cordes. Va remuntar amb un 25-22 i va tancar el tie-break 15-13. En punts, 112 a 110.",
  "Jan Joustra va ser el màxim anotador amb 22 punts (18 en atac, 2 blocs i 2 asos). Nicolau Joustra va ser l’atacant més eficaç, amb un 44%, i un dels pilars del bloc: 6 dels 16 punts de l’equip a la xarxa. Richard va aguantar la recepció amb un 80% positiva en 25 pilotes.",
  "No va ser un partit brillant en atac (22% d’eficàcia, amb 23 errors o blocs), però el bloc i la paciència van sostenir l’equip: el rival va cometre 41 errors, 14 més que Mundet en errors no forçats."],
 analista={"bien":["Bloc: 16 punts.","Amb bona recepció, el 64% de les col·locacions va acabar en punt.","La set, la pilota més rendible (75%)."],
  "mejorar":["La baixada a la segona meitat del partit: l’eficàcia d’atac va caure del 38% al 12%.","Repartir més el joc entre atacants.","Revisar la pipe, la pilota menys rendible."]}),
"sf-lleida-ida": dict(
 titulo="Un rival superior a Lleida",
 entradilla="El femení A cau 3–1 contra el Cecell Lleida, que va imposar el seu ritme.",
 texto=["Partit complicat contra un rival superior que va marcar el ritme. Mundet va arrencar un set, però no va saber aprofitar els moments més baixos de les locals per ficar-se de debò al partit.",
  "Toca continuar treballant i aprendre dels errors per millorar."]),
"sf-arcs-ida": dict(
 titulo="Ensopegada a Els Arcs",
 entradilla="Derrota 3–0 en un partit fluix del femení A.",
 texto=["Va faltar controlar l’error i apretar amb el servei, com exigeix la categoria.",
  "Un inici de temporada amb dificultats: toca analitzar què falla, treballar-ho i fer un pas endavant."]),
"sm-j1": dict(
 titulo="Un debut amb gust de poc",
 entradilla="Tornada a Primera Nacional amb derrota 1–3 contra un Eivissa amb jugadors de molta experiència i qualitat.",
 texto=["Bon partit del primer equip, tot i que amb moltes fases del joc per millorar. Mundet va anar per davant a tots els sets i va tenir opcions d’endur-se el premi.",
  "La bona defensa i l’experiència del rival, sumades als errors propis, van decantar la balança cap a l’equip visitant. No va ser el millor inici possible del retorn a la categoria, però el missatge va ser clar: continuar treballant."]),
}
