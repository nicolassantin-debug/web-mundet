"""Genera la versió en català de la web a partir de la castellana.

  site/index.html + tools/ca/ui.py       -> site/ca.html   (servida a /ca)
  site/data.json  + tools/ca/data_ca.py  -> site/data.ca.json

Ús (des de l'arrel del repo):  /usr/bin/python3 -I tools/make_ca.py
Després, tools/make_cronicas.py genera també les pàgines /ca/cronica/.
Cada setmana: afegir a tools/ca/data_ca.py la crònica nova (CRON) i les frases noves (STR).
L'script avisa de tot el que queda en castellà.
"""
import copy, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools", "ca"))
import ui, data_ca  # noqa: E402

SITE = os.path.join(ROOT, "site")

# ---------- pàgina
src = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
html = src
missing = []
for es, ca in sorted(ui.PAIRS, key=lambda p: -len(p[0])):
    if es not in html:
        if es not in src:
            missing.append(es)
        continue
    html = html.replace(es, ca)
open(os.path.join(SITE, "ca.html"), "w", encoding="utf-8").write(html)
print("ca.html escrit.", len(ui.PAIRS), "parelles;", len(missing), "no trobades a index.html")
for m in missing:
    print("  [no trobada]", m[:110])

# ---------- dades
d = json.load(open(os.path.join(SITE, "data.json"), encoding="utf-8"))
out = copy.deepcopy(d)
SKIP = {"id", "foto", "url", "post", "ig", "img", "cartel", "cronica", "directo_url", "canal", "fecha"}
KEEP = {"rival", "corto", "pabellon", "nombre_rival"}  # noms propis

for c in out.get("cronicas", []):
    t = data_ca.CRON.get(c["id"])
    if not t:
        print("  [crònica sense traduir]", c["id"])
        continue
    c.update(copy.deepcopy(t))

left = set()
SPANISH = re.compile(r"[áéíóúñ¿¡]|\b(el|los|las|del|con|por|para|una|que|partido|victoria|equipo|semana)\b", re.I)

def tr(x, key=None, path=""):
    if isinstance(x, dict):
        return {k: (v if k in SKIP else tr(v, k, path + "." + k)) for k, v in x.items()}
    if isinstance(x, list):
        return [tr(v, key, path) for v in x]
    if isinstance(x, str):
        if x in data_ca.STR:
            return data_ca.STR[x]
        if key not in KEEP and "/yt" not in path and SPANISH.search(x) and not path.startswith(".plantilla.nombre"):
            left.add((path, x))
    return x

out = tr(out)
# els camps de crònica traduïts (CRON) ja són en català: no cal avisar-ne
DONE = {".cronicas.titulo", ".cronicas.entradilla", ".cronicas.texto", ".cronicas.analista.bien", ".cronicas.analista.mejorar"}
left = {(p, s) for (p, s) in left if p not in DONE}
out["lang"] = "ca"
json.dump(out, open(os.path.join(SITE, "data.ca.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("data.ca.json escrit.")
noise = {".youtube.recientes.titulo", ".calendario.yt.titulo", ".instagram.cuenta", ".plantilla.nombre", ".temporada.lideres"}
rest = sorted((p, s) for p, s in left if p not in noise)
print(len(rest), "textos possiblement en castellà:")
for p, s in rest:
    print("  ", p, "|", s[:100])
