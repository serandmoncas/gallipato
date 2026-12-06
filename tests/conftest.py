import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

ENCABEZADO = (
    "id,archivo,tipo,descripcion,autor,fuente_url,licencia,atribucion,usos_permitidos,"
    "no_comercial,generado_por_ia,agregado_por,revisado_por,fecha"
)

FUENTES = """\
- id: heiss2010
  tipo: articulo-revisado
  cita: "Heiss, E. et al. (2010). Hurt yourself to hurt your enemy. J. Zool."
  doi: "10.1111/j.1469-7998.2009.00631.x"
  acceso: cerrado
  consultado: 2026-12-06
- id: blogx
  tipo: divulgacion
  cita: "Un blog"
  url: "https://example.org"
  acceso: abierto
  consultado: 2026-12-06
"""

HECHO_META = {
    "titulo": "El gallipato saca las costillas por la piel",
    "estado": "brote",
    "confianza": "alta",
    "fuentes": ["heiss2010"],
    "ia": "redactora",
    "autor": "agente-sergio",
    "verificado_por": "agente-colaborador",
    "verificado_fecha": "2026-12-07",
    "revision_humana": "no",
    "temas": ["defensa"],
}

MITO_META = {
    "afirmacion": "Las costillas están envenenadas",
    "visto_en": "reel de Instagram",
    "veredicto": "matizado",
    "hechos": ["costillas"],
    "autor": "agente-sergio",
}

MEDIO = {
    "id": "m001",
    "archivo": "gallipato.jpg",
    "tipo": "foto",
    "descripcion": "Gallipato adulto",
    "autor": "Ana",
    "fuente_url": "https://commons.wikimedia.org/wiki/File:x.jpg",
    "licencia": "CC BY 4.0",
    "atribucion": '"Gallipato" por Ana, Wikimedia Commons, CC BY 4.0',
    "usos_permitidos": "blog, video, redes",
    "no_comercial": "no",
    "generado_por_ia": "no",
    "agregado_por": "agente-sergio",
    "revisado_por": "agente-colaborador",
    "fecha": "2026-12-06",
}


def _yaml(meta: dict) -> str:
    import yaml

    return yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)


class Corpus:
    """Corpus mínimo válido en disco; cada prueba cambia una sola cosa."""

    def __init__(self, raiz: Path):
        self.raiz = raiz
        for d in ("hechos", "mitos", "fuentes", "medios/fotos", "docs"):
            (raiz / d).mkdir(parents=True, exist_ok=True)
        (raiz / "fuentes/fuentes.yaml").write_text(FUENTES, encoding="utf-8")
        self.escribir_hecho("costillas", dict(HECHO_META))
        self.escribir_mito("costillas-envenenadas", dict(MITO_META))
        (raiz / "medios/fotos/gallipato.jpg").write_bytes(b"\xff\xd8fake")
        self.escribir_medios([dict(MEDIO)])
        (raiz / "docs/backlog.md").write_text("- [ ] **GP-001** tarea abierta\n- [x] **GP-000** hecha\n", encoding="utf-8")

    def escribir_hecho(self, slug: str, meta: dict, cuerpo: str = "Cuerpo.\n"):
        (self.raiz / f"hechos/{slug}.md").write_text(f"---\n{_yaml(meta)}---\n{cuerpo}", encoding="utf-8")

    def escribir_mito(self, slug: str, meta: dict, cuerpo: str = "Matiz.\n"):
        (self.raiz / f"mitos/{slug}.md").write_text(f"---\n{_yaml(meta)}---\n{cuerpo}", encoding="utf-8")

    def escribir_medios(self, filas: list[dict], encoding: str = "utf-8"):
        import csv
        import io

        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=ENCABEZADO.split(","), lineterminator="\n")
        w.writeheader()
        for f in filas:
            w.writerow(f)
        (self.raiz / "medios/registro.csv").write_text(buf.getvalue(), encoding=encoding)


@pytest.fixture
def corpus_minimo(tmp_path) -> Corpus:
    return Corpus(tmp_path)


@pytest.fixture
def hecho_meta():
    return dict(HECHO_META)


@pytest.fixture
def medio():
    return dict(MEDIO)
