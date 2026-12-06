# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Genera la página de revisión del corpus: un solo HTML autónomo.

Uso: uv run scripts/pagina.py [raiz] [-o pagina/index.html]
"""
from __future__ import annotations

import argparse
import base64
import mimetypes
import sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from corpus import cargar_hechos, cargar_medios, cargar_mitos, nfc  # noqa: E402
from verificar import METAS, verificar  # noqa: E402

CSS = """
:root{--tinta:#1f2a24;--suave:#5b6b62;--fondo:#f7f5ef;--tarjeta:#fff;--acento:#b5541c;--borde:#e2ddd0}
@media (prefers-color-scheme:dark){:root{--tinta:#e9e6dc;--suave:#a8b0a9;--fondo:#161a17;--tarjeta:#1f2420;--borde:#333a34;--acento:#e08a4f}}
*{box-sizing:border-box}body{margin:0;font:16px/1.55 system-ui,-apple-system,sans-serif;color:var(--tinta);background:var(--fondo)}
main{max-width:980px;margin:0 auto;padding:32px 20px 64px}
h1{font-size:1.9rem;margin:0 0 4px}h2{margin:40px 0 12px;font-size:1.3rem;border-bottom:2px solid var(--borde);padding-bottom:6px}
.sub{color:var(--suave);margin:0 0 20px}
.metas{display:flex;gap:12px;flex-wrap:wrap}.meta{background:var(--tarjeta);border:1px solid var(--borde);border-radius:10px;padding:10px 14px;min-width:150px}
.meta b{display:block;font-size:1.5rem}
.lista{display:grid;gap:10px}.item{background:var(--tarjeta);border:1px solid var(--borde);border-radius:10px;padding:12px 14px}
.item h3{margin:0 0 6px;font-size:1.02rem}.chips{display:flex;gap:6px;flex-wrap:wrap;font-size:.8rem}
.chip{border:1px solid var(--borde);border-radius:999px;padding:1px 8px;color:var(--suave)}
.alerta{border-color:var(--acento);color:var(--acento);font-weight:600}
.galeria{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}
.galeria img{width:100%;max-width:480px;height:180px;object-fit:cover;border-radius:8px;display:block}
.atrib{font-size:.85rem;color:var(--suave);margin:6px 0 0}
.vacio{color:var(--suave);font-style:italic}
details{margin-top:6px}summary{cursor:pointer;color:var(--suave);font-size:.85rem}
"""


def _chip(texto: str, alerta: bool = False) -> str:
    return f'<span class="chip{" alerta" if alerta else ""}">{escape(texto)}</span>'


def _hechos(raiz: Path) -> str:
    items = []
    for h in cargar_hechos(raiz):
        m = h.meta
        if h.error:
            items.append(f'<div class="item"><h3>{escape(h.slug)}</h3>{_chip("Error: " + h.error, True)}</div>')
            continue
        verif = str(m.get("verificado_por") or "").strip()
        chips = [
            _chip(f"estado: {m.get('estado', '?')}"),
            _chip(f"confianza: {m.get('confianza', '?')}"),
            _chip(f"verificó: {verif}" if verif else "sin verificar", not verif),
            _chip(f"autor: {m.get('autor', '?')}"),
        ]
        if str(m.get("revision_humana", "")).strip() == "pendiente":
            chips.append(_chip("Revisión humana pendiente", True))
        items.append(
            f'<div class="item" id="h-{escape(h.slug)}"><h3>{escape(str(m.get("titulo", h.slug)))}</h3>'
            f'<div class="chips">{"".join(chips)}</div>'
            f'<details><summary>Ver texto y fuentes</summary><p>{escape(h.cuerpo).replace(chr(10) * 2, "</p><p>")}</p>'
            f'<p class="atrib">Fuentes: {escape(", ".join(map(str, m.get("fuentes") or [])))}</p></details></div>')
    return "".join(items) or '<p class="vacio">Aún no hay hechos.</p>'


def _mitos(raiz: Path) -> str:
    items = []
    for mi in cargar_mitos(raiz):
        m = mi.meta
        enlaces = ", ".join(f'<a href="#h-{escape(str(s))}">{escape(str(s))}</a>' for s in m.get("hechos") or [])
        items.append(
            f'<div class="item"><h3>{escape(str(m.get("afirmacion", mi.slug)))}</h3>'
            f'<div class="chips">{_chip("veredicto: " + str(m.get("veredicto", "?")), m.get("veredicto") != "cierto")}'
            f'{_chip("visto en: " + str(m.get("visto_en", "?")))}</div>'
            f'<p class="atrib">Hechos que lo corrigen: {enlaces or "—"}</p></div>')
    return "".join(items) or '<p class="vacio">Aún no hay mitos.</p>'


def _miniatura(raiz: Path, archivo: str) -> str:
    carpeta = raiz / "medios" / "fotos"
    for p in carpeta.iterdir() if carpeta.is_dir() else []:
        if nfc(p.name) == nfc(archivo):
            tipo = mimetypes.guess_type(p.name)[0] or "image/jpeg"
            datos = base64.b64encode(p.read_bytes()).decode("ascii")
            return f'<img alt="" src="data:{tipo};base64,{datos}">'
    return '<p class="vacio">Archivo no encontrado.</p>'


def _medios(raiz: Path) -> str:
    items = []
    for f in cargar_medios(raiz):
        lic = f.get("licencia", "")
        chips = [_chip(lic or "sin licencia", not lic), _chip(f.get("tipo", "?"))]
        if f.get("no_comercial") == "si":
            chips.append(_chip("No comercial", True))
        if "-ND" in lic:
            chips.append(_chip("Solo sin modificar", True))
        if f.get("generado_por_ia") == "si":
            chips.append(_chip("Generado con IA", True))
        if not f.get("revisado_por"):
            chips.append(_chip("sin revisar", True))
        if f.get("tipo") == "video":
            vista = f'<p><a href="{escape(f.get("fuente_url", ""))}">▶ Ver video en el origen</a></p>'
        else:
            vista = _miniatura(raiz, f.get("archivo", ""))
        items.append(
            f'<div class="item">{vista}<h3>{escape(f.get("id", ""))} · {escape(f.get("descripcion", ""))}</h3>'
            f'<div class="chips">{"".join(chips)}</div>'
            f'<p class="atrib">{escape(f.get("atribucion", ""))}</p></div>')
    return f'<div class="galeria">{"".join(items)}</div>' if items else '<p class="vacio">Aún no hay medios.</p>'


def _pendientes(raiz: Path) -> str:
    ruta = raiz / "docs" / "backlog.md"
    if not ruta.exists():
        return '<p class="vacio">Sin backlog.</p>'
    abiertas = [l[len("- [ ] "):] for l in ruta.read_text(encoding="utf-8").splitlines() if l.startswith("- [ ] ")]
    return "<ul>" + "".join(f"<li>{escape(t.replace('**', ''))}</li>" for t in abiertas) + "</ul>" if abiertas \
        else '<p class="vacio">No hay pendientes abiertos.</p>'


def generar_html(raiz: Path) -> str:
    raiz = Path(raiz)
    inf = verificar(raiz)
    c = inf.conteos
    metas = "".join(
        f'<div class="meta"><b>{valor} / {meta}</b>{escape(nombre)}</div>' for nombre, valor, meta in [
            ("hechos verificados", c.get("hechos_verificados", 0), METAS["hechos_verificados"]),
            ("medios", c.get("medios", 0), METAS["medios"]),
            ("mitos", c.get("mitos", 0), METAS["mitos"]),
        ])
    estado = (f'{_chip(f"{len(inf.errores)} errores en el chequeo", True)}' if inf.errores
              else _chip("chequeo sin errores"))
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Gallipato — revisión del corpus</title><style>{CSS}</style></head>
<body><main>
<h1>Gallipato — revisión del corpus</h1>
<p class="sub"><em>Pleurodeles waltl</em> · Sergio Monsalve y un colaborador · {estado}</p>
<div class="metas">{metas}</div>
<h2>Hechos</h2><div class="lista">{_hechos(raiz)}</div>
<h2>Mitos</h2><div class="lista">{_mitos(raiz)}</div>
<h2>Medios</h2>{_medios(raiz)}
<h2>Pendientes</h2>{_pendientes(raiz)}
</main></body></html>
"""


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Página de revisión del corpus del gallipato")
    ap.add_argument("raiz", nargs="?", default=".")
    ap.add_argument("-o", "--salida", default="pagina/index.html")
    a = ap.parse_args(argv[1:])
    salida = Path(a.salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(generar_html(Path(a.raiz)), encoding="utf-8")
    print(f"Página escrita en {salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
