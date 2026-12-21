"""Crea una copia .webp de cada foto .jpg/.png de site/img que aún no la tenga (o que sea más antigua que el original).
La web carga las .webp; los .jpg/.png se conservan para las vistas previas (og:image) y como original.
Se ejecuta solo desde make_cronicas.py; también se puede lanzar a mano: python3 tools/make_webp.py"""
import os, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "img")
CWEBP = next((p for p in ("/opt/homebrew/bin/cwebp", "/usr/local/bin/cwebp", "cwebp") if p == "cwebp" or os.path.exists(p)), "cwebp")

def run(verbose=True):
    n = before = after = 0
    for d, _, fs in os.walk(ROOT):
        for f in fs:
            b, ext = os.path.splitext(f)
            if ext.lower() not in (".jpg", ".jpeg", ".png"): continue
            src = os.path.join(d, f); dst = os.path.join(d, b + ".webp")
            if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src): continue
            q = ["-q", "90", "-alpha_q", "100"] if ext.lower() == ".png" else ["-q", "78"]
            subprocess.run([CWEBP, "-quiet", "-m", "6", "-mt", "-metadata", "none", *q, src, "-o", dst], check=True)
            n += 1; before += os.path.getsize(src); after += os.path.getsize(dst)
    if verbose: print(f"webp: {n} nuevas" + (f" ({before/1e6:.1f} MB -> {after/1e6:.1f} MB)" if n else ""))

if __name__ == "__main__":
    run()
