"""Fotos que se agregan desde el catálogo del Bruna ERP (hoja "Fotos" de la planilla de stock).

Cada fila trae Modelo, Color y el link de la foto. Se anotan en stock/fotos_alta.json con la misma
llave que usa la página (modelo sin "Salomon" | color normalizado). Después fotos_externas.py las
descarga y las guarda en stock/fotos/, así la página no depende del link original.
"""
import csv, json, os, re, unicodedata

RUTA = os.path.join("stock", "fotos_alta.json")

def norm_color(c):
    c = unicodedata.normalize("NFD", str(c).lower())
    c = "".join(ch for ch in c if unicodedata.category(ch) != "Mn")
    c = c.replace("vanilla", "vainilla").replace("grey", "gray")
    c = re.sub(r"\s*/\s*", " / ", c)
    return re.sub(r"\s+", " ", c).strip()

def llave(modelo, color):
    m = re.sub(r"\s*\(.*?\)\s*", " ", str(modelo)).strip().lower()
    m = re.sub(r"^salomon\s+", "", m)
    return m + "|" + norm_color(color)

def main():
    if not os.path.exists("fotos_erp.csv"):
        return
    filas = list(csv.DictReader(open("fotos_erp.csv", encoding="utf-8")))
    try:
        fa = json.load(open(RUTA, encoding="utf-8"))
    except (OSError, ValueError):
        fa = {}
    n = 0
    for r in filas:
        m, c, u = (r.get("Modelo") or "").strip(), (r.get("Color") or "").strip(), (r.get("Foto") or "").strip()
        if not (m and c and u.startswith("http")):
            continue
        k = llave(m, c)
        if fa.get(k) != u:
            fa[k] = u; n += 1
    if n:
        json.dump(fa, open(RUTA, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Fotos del ERP:", len(filas), "filas,", n, "nuevas o cambiadas")

if __name__ == "__main__":
    main()
