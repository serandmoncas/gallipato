# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright>=1.45", "httpx", "python-dotenv"]
# ///
"""Short v1: voz sintética de Azure + fotos del corpus + animación v1 → short-v1.mp4 (1080×1920).

La voz es un marcador de posición: la versión final la graban Sergio y un colaborador.
Uso (desde la raíz del repo): AZURE_ENV=ruta/.env uv run productos/02-guion-short/v1/generar.py
Necesita AZURE_SPEECH_KEY y AZURE_SPEECH_REGION (en el entorno o en el .env indicado).
"""
import os
import subprocess
import tempfile
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xesc

import httpx
from dotenv import dotenv_values
from playwright.sync_api import sync_playwright

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
FOTOS = RAIZ / "medios" / "fotos"
ANIM = RAIZ / "productos" / "04-storyboard-animacion" / "v1" / "animacion-v1.mp4"
VOZ = "es-CO-GonzaloNeural"

# (texto dicho, fondo, texto en pantalla, crédito, por_verificar)
# fondo: nombre de foto, o ("anim", inicio_s) para un tramo de la animación v1
ESCENAS = [
    ("Este animal se clava sus propias costillas… desde adentro.",
     "s003-adulto-rio-duraton.jpg", "¿Costillas envenenadas?", "David Perez · CC BY 3.0", False),
    ("Es el gallipato, un tritón de España y Portugal. Cuando lo atrapan, gira las costillas hacia adelante.",
     ("anim", 2.5), "Gira las costillas", "", True),
    ("Y las puntas salen por estas verrugas naranjas. No tiene agujeros: rompe su propia piel, cada vez.",
     "s001-gallipato-flecha.png", "Sin poros. Se rompe la piel.", "Václav Gvoždík · CC BY-SA 2.5", False),
    ("Pero ojo: las costillas no tienen veneno. El veneno lo suelta la piel. Que la punta salga untada es una suposición de 1978. Nadie lo ha medido.",
     ("anim", 10.0), "El veneno es de la piel", "", False),
    ("Y aun así, se pincha y sigue como si nada. Cómo cicatriza tan bien, todavía es un misterio.",
     "s004-adulto-espana.jpg", "Se cura solo (y no se sabe cómo)", "Diego González Dopico · CC BY 4.0", True),
    ("Armamos todo esto con fuentes, a la vista. ¿Qué animal investigamos después? Déjalo en comentarios.",
     "s003-adulto-rio-duraton.jpg", "¿Qué animal sigue? 👇", "David Perez · CC BY 3.0", False),
]

CSS = """*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:transparent;
font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;color:#fff}
.foto{position:absolute;inset:0;background-size:cover;background-position:center}
.velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,20,15,.1) 40%,rgba(10,20,15,.85) 85%)}
.caja{position:absolute;left:70px;right:70px;bottom:330px;text-align:center}
h1{font-size:84px;line-height:1.05;font-weight:800;text-shadow:0 3px 20px rgba(0,0,0,.6)}
.pv{display:inline-block;margin-top:22px;font-size:30px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;
background:#ff9a3c;color:#14211b;border-radius:10px;padding:4px 14px}
.credito{position:absolute;left:0;right:0;bottom:200px;text-align:center;font-size:26px;opacity:.75}
.ia{position:absolute;top:70px;left:0;right:0;text-align:center;font-size:26px;opacity:.7}"""


def tts(texto: str, destino: Path, clave: str, region: str) -> None:
    ssml = (f'<speak version="1.0" xml:lang="es-CO"><voice name="{VOZ}">'
            f'<prosody rate="+8%">{xesc(texto)}</prosody></voice></speak>')
    r = httpx.post(f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1",
                   headers={"Ocp-Apim-Subscription-Key": clave, "Content-Type": "application/ssml+xml",
                            "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3",
                            "User-Agent": "gallipato-short"}, content=ssml.encode(), timeout=60)
    r.raise_for_status()
    if not r.content:
        raise RuntimeError("Azure devolvió audio vacío")
    destino.write_bytes(r.content)


def duracion(ruta: Path) -> float:
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", str(ruta)]).strip())


def capa_html(fondo, titulo, credito, pv) -> str:
    foto = (f'<div class="foto" style="background-image:url(\'{(FOTOS / fondo).as_uri()}\')"></div><div class="velo"></div>'
            if isinstance(fondo, str) else "")
    marca = '<div class="pv">por verificar</div>' if pv else ""
    caja = (f'<div class="caja"><h1>{escape(titulo)}</h1>{marca}</div>' if foto else
            f'<div class="caja" style="top:1720px;bottom:auto">{marca}</div>')
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{foto}'
            f'<div class="ia"{"" if foto else " style=\"top:auto;bottom:90px\""}>Voz sintética (borrador) · gallipato v1</div>{caja}'
            f'<div class="credito">{escape(credito)}</div></body></html>')


def main():
    env = {**dotenv_values(os.environ.get("AZURE_ENV", "")), **os.environ}
    clave, region = env.get("AZURE_SPEECH_KEY"), env.get("AZURE_SPEECH_REGION")
    if not clave or not region:
        raise SystemExit("Faltan AZURE_SPEECH_KEY / AZURE_SPEECH_REGION")
    tmp = Path(tempfile.mkdtemp())
    tramos = []
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="chrome")
        pag = nav.new_page(viewport={"width": 1080, "height": 1920})
        for i, (texto, fondo, titulo, credito, pv) in enumerate(ESCENAS):
            mp3 = tmp / f"voz{i}.mp3"
            tts(texto, mp3, clave, region)
            dur = duracion(mp3) + 0.35
            html = tmp / f"capa{i}.html"
            html.write_text(capa_html(fondo, titulo, credito, pv), encoding="utf-8")
            pag.goto(html.as_uri())
            png = tmp / f"capa{i}.png"
            pag.screenshot(path=str(png), omit_background=not isinstance(fondo, str))
            out = tmp / f"tramo{i}.mp4"
            if isinstance(fondo, str):  # foto con zoom lento
                video = ["-i", str(png)]
                filtro = (f"[0]scale=1188:2112,zoompan=z='1+0.0008*on':d={int(dur*30)}:s=1080x1920:fps=30,"
                          "format=yuv420p[v]")
            else:  # tramo de la animación con la capa de texto encima (solo el título)
                video = ["-ss", str(fondo[1]), "-i", str(ANIM), "-loop", "1", "-i", str(png)]
                filtro = "[0]tpad=stop_mode=clone:stop_duration=20[a];[a][1]overlay,format=yuv420p[v]"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *video, "-i", str(mp3),
                            "-filter_complex", filtro, "-map", "[v]", "-map", f"{video.count('-i')}:a",
                            "-t", f"{dur:.2f}", "-r", "30", "-c:v", "libx264", "-c:a", "aac", "-ar", "44100",
                            "-af", "apad", str(out)], check=True)
            tramos.append(out)
            print(f"escena {i + 1}: {dur:.1f} s")
        nav.close()
    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{t}'\n" for t in tramos))
    salida = AQUI / "short-v1.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                    "-c", "copy", str(salida)], check=True)
    print(salida, f"{duracion(salida):.1f} s")


if __name__ == "__main__":
    main()
