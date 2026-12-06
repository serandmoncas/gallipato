# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright>=1.45"]
# ///
"""Renderiza animacion.html cuadro a cuadro y arma animacion-v1.mp4 (1080×1920, 30 fps).

Uso (desde la raíz del repo): uv run productos/04-storyboard-animacion/v1/render.py [carpeta_temporal]
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
FPS = 30


def main():
    tmp = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp())
    tmp.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="chrome")
        pag = nav.new_page(viewport={"width": 1080, "height": 1920})
        pag.goto((AQUI / "animacion.html").as_uri() + "?render=1")
        dur = pag.evaluate("window.DURACION")
        lienzo = pag.locator("#c")
        pag.add_style_tag(content="canvas{width:1080px!important;max-width:none!important}")
        for n in range(int(dur * FPS)):
            pag.evaluate(f"window.dibujar({n / FPS})")
            lienzo.screenshot(path=str(tmp / f"f{n:05d}.png"))
        nav.close()
    salida = AQUI / "animacion-v1.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "f%05d.png"),
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", str(salida)], check=True)
    print(salida)


if __name__ == "__main__":
    main()
