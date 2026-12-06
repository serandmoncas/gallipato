# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Cargadores compartidos del corpus: hechos, mitos, fuentes y medios."""
from __future__ import annotations

import csv
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import yaml

COLUMNAS_MEDIOS = [
    "id", "archivo", "tipo", "descripcion", "autor", "fuente_url", "licencia", "atribucion",
    "usos_permitidos", "no_comercial", "generado_por_ia", "agregado_por", "revisado_por", "fecha",
]


def nfc(texto: str) -> str:
    return unicodedata.normalize("NFC", texto)


@dataclass
class Nota:
    ruta: Path
    slug: str
    meta: dict = field(default_factory=dict)
    cuerpo: str = ""
    error: str | None = None


def leer_nota(ruta: Path) -> Nota:
    nota = Nota(ruta=ruta, slug=nfc(ruta.stem))
    texto = ruta.read_text(encoding="utf-8-sig")
    if not texto.startswith("---"):
        nota.error = "no tiene frontmatter (debe empezar con '---')"
        return nota
    partes = texto.split("\n---", 1)
    if len(partes) < 2:
        nota.error = "el frontmatter no se cierra con '---'"
        return nota
    bruto, resto = partes[0][3:], partes[1]
    try:
        meta = yaml.safe_load(bruto) or {}
    except yaml.YAMLError as e:
        nota.error = f"frontmatter con YAML inválido: {str(e).splitlines()[0]}"
        return nota
    if not isinstance(meta, dict):
        nota.error = "el frontmatter no es un diccionario de campos"
        return nota
    nota.meta = meta
    nota.cuerpo = resto.lstrip("\n")
    return nota


def _cargar_notas(carpeta: Path) -> list[Nota]:
    if not carpeta.is_dir():
        return []
    return [leer_nota(p) for p in sorted(carpeta.glob("*.md"))]


def cargar_hechos(raiz: Path) -> list[Nota]:
    return _cargar_notas(Path(raiz) / "hechos")


def cargar_mitos(raiz: Path) -> list[Nota]:
    return _cargar_notas(Path(raiz) / "mitos")


def cargar_fuentes_lista(raiz: Path) -> list[dict]:
    """Lista cruda (para detectar ids duplicados). Lanza ValueError si el YAML no es una lista."""
    ruta = Path(raiz) / "fuentes" / "fuentes.yaml"
    if not ruta.exists():
        return []
    datos = yaml.safe_load(ruta.read_text(encoding="utf-8-sig")) or []
    if not isinstance(datos, list):
        raise ValueError("fuentes/fuentes.yaml debe ser una lista de fuentes")
    return [d for d in datos if isinstance(d, dict)]


def cargar_fuentes(raiz: Path) -> dict[str, dict]:
    return {str(f.get("id")): f for f in cargar_fuentes_lista(raiz)}


def leer_registro(raiz: Path) -> tuple[list[str], list[dict]]:
    """Devuelve (columnas del encabezado, filas). Lee con utf-8-sig para tolerar el BOM de Excel."""
    ruta = Path(raiz) / "medios" / "registro.csv"
    if not ruta.exists():
        return [], []
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        filas = [{k: (v or "").strip() for k, v in fila.items() if k is not None} for fila in lector]
        return list(lector.fieldnames or []), filas


def cargar_medios(raiz: Path) -> list[dict]:
    return leer_registro(raiz)[1]
