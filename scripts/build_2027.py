"""Genera /2027/index.html (Temporada 2027) a partir de stock/index.html.
Es la misma página: con <base href="/stock/"> usa los mismos datos y fotos, y al verse en /2027/ muestra solo los colores "Nuevo color" del ERP."""
import os
src = open("stock/index.html", encoding="utf-8").read()
R = [
    ('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/stock/">'),
    ('<title>Bruna.cr · Disponible</title>', '<title>Bruna.cr · Temporada 2027</title>'),
    ('<meta name="description" content="Mirá lo disponible en tu talla en Bruna.cr: sneakers originales en Costa Rica.">',
     '<meta name="description" content="Los colores nuevos de Salomon para 2027 en Bruna.cr. Reservá tu talla antes de que lleguen.">'),
    ('content="Bruna.cr · ¿Qué hay en tu talla?"', 'content="Bruna.cr · Temporada 2027"'),
    ('content="Mirá lo disponible en tu talla en Bruna.cr: sneakers originales en Costa Rica."', 'content="Los colores nuevos de Salomon para 2027. Reservá tu talla antes de que lleguen."'),
    ('content="https://brunacr.info/stock/"', 'content="https://brunacr.info/2027/"'),
    ('<div class="slogan">A TU PASO</div>', '<div class="slogan">COLORES NUEVOS · SALOMON</div>'),
    ('<h1>¿Qué hay en tu talla?</h1>', '<h1>Temporada 2027</h1>'),
    ('<p>Elegí tu talla y te mostramos lo que hay. Todo original, con envío a todo el país.</p>',
     '<p>Los colores nuevos que llegan con el primer lote del año. Reservá tu talla desde ya, todo original y con envío a todo el país.</p>'),
    ('<div class="msg">Cargando lo disponible…</div>', '<div class="msg">Cargando los colores nuevos…</div>'),
]
for a, b in R:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
os.makedirs("2027", exist_ok=True)
open("2027/index.html", "w", encoding="utf-8").write(src)
print("2027/index.html listo")
