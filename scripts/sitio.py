# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6", "markdown>=3.5"]
# ///
"""Construye el sitio público del piloto (GitHub Pages).

Uso: uv run scripts/sitio.py [raiz] [-o _site]
Páginas: index.html (método + enlaces), corpus.html (página de revisión) y
productos/<nombre>/index.html (una por carpeta de productos/ con README.md).
Las imágenes se enlazan como ../../medios/fotos/<archivo>, que funciona igual en GitHub y en el sitio.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from html import escape
from pathlib import Path

import markdown

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pagina import CSS, generar_html  # noqa: E402

MERMAID = ('<script type="module">import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";'
           'mermaid.initialize({startOnLoad:true});</script>')

EXTRA_CSS = """
nav{display:flex;gap:14px;flex-wrap:wrap;font-size:.95rem;margin-bottom:24px}
nav a{color:var(--acento);text-decoration:none}nav a:hover{text-decoration:underline}
table{border-collapse:collapse;width:100%;font-size:.92rem;margin:12px 0}
th,td{border:1px solid var(--borde);padding:6px 8px;text-align:left;vertical-align:top}
blockquote{border-left:3px solid var(--acento);margin:12px 0;padding:4px 14px;color:var(--suave)}
code{background:var(--tarjeta);border:1px solid var(--borde);border-radius:4px;padding:0 4px;font-size:.88em}
pre{background:var(--tarjeta);border:1px solid var(--borde);border-radius:8px;padding:12px;overflow:auto}
pre code{border:0;padding:0}img{max-width:100%;border-radius:8px}
.tarjetas{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}
.tarjetas a{display:block;background:var(--tarjeta);border:1px solid var(--borde);border-radius:10px;padding:14px;color:var(--tinta);text-decoration:none}
.tarjetas a:hover{border-color:var(--acento)}
"""


def _md_a_html(texto: str) -> str:
    # Los bloques ```mermaid se convierten en <pre class="mermaid"> para el script del cliente.
    texto = re.sub(r"```mermaid\n(.*?)```", lambda m: f'<pre class="mermaid">{escape(m.group(1))}</pre>',
                   texto, flags=re.S)
    return markdown.markdown(texto, extensions=["tables", "fenced_code"])


def _titulo(texto: str, defecto: str) -> str:
    m = re.search(r"^# (.+)$", texto, flags=re.M)
    return m.group(1).strip() if m else defecto


def _pagina(titulo: str, cuerpo: str, base: str = "") -> str:
    nav = (f'<nav><a href="{base}index.html">Método</a><a href="{base}corpus.html">Corpus</a>'
           f'<a href="https://github.com/serandmoncas/gallipato">Repositorio</a></nav>')
    return (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(titulo)} — Gallipato</title><style>{CSS}{EXTRA_CSS}</style></head>'
            f'<body><main>{nav}{cuerpo}</main>{MERMAID}</body></html>\n')


def _productos(raiz: Path) -> list[tuple[str, str, Path]]:
    """(nombre de carpeta, título, ruta del README) de cada producto, en orden."""
    carpeta = raiz / "productos"
    salida = []
    for d in sorted(p for p in carpeta.iterdir() if p.is_dir()) if carpeta.is_dir() else []:
        readme = d / "README.md"
        if readme.exists():
            salida.append((d.name, _titulo(readme.read_text(encoding="utf-8"), d.name), readme))
    return salida


def construir(raiz: Path, salida: Path) -> None:
    raiz, salida = Path(raiz), Path(salida)
    if salida.exists():
        shutil.rmtree(salida)
    (salida / "productos").mkdir(parents=True)
    fotos = raiz / "medios" / "fotos"
    if fotos.is_dir():
        shutil.copytree(fotos, salida / "medios" / "fotos", ignore=shutil.ignore_patterns(".*"))

    productos = _productos(raiz)
    for nombre, titulo, readme in productos:
        html = _md_a_html(readme.read_text(encoding="utf-8"))
        destino = salida / "productos" / nombre
        destino.mkdir()
        (destino / "index.html").write_text(_pagina(titulo, html, base="../../"), encoding="utf-8")
        for recurso in readme.parent.iterdir():  # imágenes propias del producto, junto a su página
            if recurso.suffix.lower() in {".png", ".jpg", ".jpeg", ".svg", ".gif", ".webp"}:
                shutil.copy2(recurso, destino / recurso.name)

    metodo = raiz / "METODO.md"
    texto = metodo.read_text(encoding="utf-8") if metodo.exists() else "# Gallipato\n"
    tarjetas = "".join(f'<a href="productos/{escape(n)}/"><b>{escape(t)}</b></a>' for n, t, _ in productos)
    cuerpo = (_md_a_html(texto)
              + '<h2>Ejemplos de piezas (piloto)</h2>'
              + (f'<div class="tarjetas">{tarjetas}</div>' if tarjetas else '<p class="vacio">Aún no hay piezas.</p>')
              + '<h2>El corpus</h2><p><a href="corpus.html">Ver los hechos, mitos y medios verificados →</a></p>')
    (salida / "index.html").write_text(_pagina(_titulo(texto, "Gallipato"), cuerpo), encoding="utf-8")

    corpus = generar_html(raiz).replace("<main>", '<main><nav><a href="index.html">← Método</a></nav>', 1)
    (salida / "corpus.html").write_text(corpus, encoding="utf-8")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Sitio público del piloto")
    ap.add_argument("raiz", nargs="?", default=".")
    ap.add_argument("-o", "--salida", default="_site")
    a = ap.parse_args(argv[1:])
    construir(Path(a.raiz), Path(a.salida))
    print(f"Sitio escrito en {a.salida}/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
