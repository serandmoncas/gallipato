# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright>=1.45"]
# ///
"""Carrusel v1: 6 láminas 1080×1350 (4:5) desde HTML, con el Chrome instalado.

Uso (desde la raíz del repo): uv run productos/03-carrusel/v1/generar.py
"""
from html import escape
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parents[3]
FOTOS = RAIZ / "medios" / "fotos"
SALIDA = Path(__file__).resolve().parent

PV = '<span class="pv">por verificar</span>'

LAMINAS = [
    # (foto, posición del recorte, etiqueta, título, texto, crédito)
    ("s003-adulto-rio-duraton.jpg", "center 60%", "1/6",
     "“Tiene costillas<br>envenenadas”",
     "Eso decía el reel. La historia real es más rara. Desliza →",
     "David Perez · Wikimedia Commons · CC BY 3.0"),
    ("s004-adulto-espana.jpg", "center", "2/6",
     "Primero, huye",
     f"Su defensa principal es escapar {PV}. Las costillas son el último recurso.",
     "Diego González Dopico · Wikimedia Commons · CC BY 4.0"),
    ("s002-ilustracion-dbcls.png", "center 35%", "3/6",
     "Gira las costillas<br>hasta 65°",
     "Cuando lo atacan, las lleva hacia adelante con los músculos de la espalda.",
     "DBCLS · Wikimedia Commons · CC BY 4.0"),
    ("s001-gallipato-flecha.png", "center", "4/6",
     "No tiene agujeros",
     "Las puntas salen por las verrugas naranjas rompiendo su propia piel. Cada vez.",
     "Václav Gvoždík · Wikimedia Commons · CC BY-SA 2.5"),
    (None, None, "5/6",
     "El veneno no está<br>en la costilla",
     "Lo pone la piel. Que la punta salga “untada” es una suposición de 1978: nadie lo ha medido.",
     ""),
    ("s003-adulto-rio-duraton.jpg", "30% 40%", "6/6",
     "¿Y el naranja?",
     f"Un estudio de 2023 sugiere que es un señuelo: atrae los mordiscos hacia las púas {PV}.<br><b>¿Qué animal investigamos después?</b>",
     "David Perez · Wikimedia Commons · CC BY 3.0"),
]

CSS = """
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;color:#fff;background:#14211b;overflow:hidden}
.foto{position:absolute;inset:0;background-size:cover}
.velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,20,15,.15) 0%,rgba(10,20,15,.35) 45%,rgba(10,20,15,.92) 78%)}
.liso{position:absolute;inset:0;background:radial-gradient(circle at 30% 30%,#2b4a3b,#101a15)}
.marca{position:absolute;top:56px;left:64px;right:64px;display:flex;justify-content:space-between;font-size:28px;letter-spacing:.08em;text-transform:uppercase;opacity:.9}
.marca b{color:#ff9a3c}
.texto{position:absolute;left:64px;right:64px;bottom:120px}
h1{font-size:92px;line-height:1.02;font-weight:800;margin-bottom:28px;text-shadow:0 2px 18px rgba(0,0,0,.4)}
p{font-size:40px;line-height:1.3;opacity:.95}
.pv{display:inline-block;font-size:24px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;background:#ff9a3c;color:#14211b;border-radius:8px;padding:2px 10px;vertical-align:middle}
.credito{position:absolute;left:64px;bottom:48px;font-size:22px;opacity:.7}
.iconos{position:absolute;top:300px;left:0;right:0;display:flex;justify-content:center;gap:120px;font-size:200px}
"""


def html(foto, pos, etiqueta, titulo, texto, credito):
    fondo = (f'<div class="foto" style="background-image:url(\'{(FOTOS / foto).as_uri()}\');background-position:{pos}"></div>'
             '<div class="velo"></div>') if foto else '<div class="liso"></div><div class="iconos">🦴 <span>💧</span></div>'
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{fondo}'
            f'<div class="marca"><span><b>Gallipato</b> · lo que el reel no te contó</span><span>{etiqueta}</span></div>'
            f'<div class="texto"><h1>{titulo}</h1><p>{texto}</p></div>'
            f'<div class="credito">{escape(credito)}</div></body></html>')


def main():
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="chrome")
        pag = nav.new_page(viewport={"width": 1080, "height": 1350})
        for i, lamina in enumerate(LAMINAS, start=1):
            tmp = SALIDA / f".lamina-{i}.html"
            tmp.write_text(html(*lamina), encoding="utf-8")
            pag.goto(tmp.as_uri())
            pag.wait_for_timeout(300)
            pag.screenshot(path=str(SALIDA / f"lamina-{i}.png"))
            tmp.unlink()
            print(f"lamina-{i}.png")
        nav.close()


if __name__ == "__main__":
    main()
