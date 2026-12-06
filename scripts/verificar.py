# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Chequeo del corpus del gallipato.

Uso: uv run scripts/verificar.py [raiz]
Sale con 0 si no hay errores y 1 si los hay. Los avisos no hacen fallar.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from corpus import (  # noqa: E402
    COLUMNAS_MEDIOS, cargar_fuentes_lista, cargar_hechos, cargar_mitos, leer_registro, nfc,
)

METAS = {"hechos_verificados": 15, "medios": 10, "mitos": 3}

CAMPOS_HECHO = ["titulo", "estado", "confianza", "fuentes", "ia", "autor",
                "verificado_por", "verificado_fecha", "revision_humana", "temas"]
CAMPOS_MITO = ["afirmacion", "visto_en", "veredicto", "hechos", "autor"]
CAMPOS_FUENTE = ["id", "tipo", "cita", "acceso", "consultado"]

VALORES = {
    "estado": {"semilla", "brote", "perenne"},
    "confianza": {"alta", "media", "baja"},
    "ia": {"entrevistadora", "editora", "lectora", "correctora", "verificadora", "redactora"},
    "veredicto": {"cierto", "matizado", "falso"},
    "tipo_fuente": {"articulo-revisado", "libro", "institucion", "base-de-datos", "divulgacion"},
    "tipo_medio": {"foto", "video", "ilustracion"},
    "si_no": {"si", "no"},
}

SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

LICENCIA = re.compile(r"^(dominio-publico|CC0 1\.0|CC BY(-NC)?(-SA|-ND)? (1\.0|2\.0|2\.5|3\.0|4\.0))$")


@dataclass
class Informe:
    errores: list[str] = field(default_factory=list)
    avisos: list[str] = field(default_factory=list)
    conteos: dict[str, int] = field(default_factory=dict)


def _vacio(v) -> bool:
    return v is None or (isinstance(v, str) and not v.strip()) or v == []


def _rel(ruta: Path, raiz: Path) -> str:
    try:
        return str(ruta.relative_to(raiz))
    except ValueError:
        return str(ruta)


def _verificar_slug(nota, r: str, inf: Informe) -> None:
    if not SLUG.match(nota.slug) or len(nota.slug) > 80:
        inf.errores.append(f"{r}: slug '{nota.slug}' no válido (solo a-z, 0-9 y guiones, sin tildes, ≤80)")


def _verificar_fuentes(raiz: Path, inf: Informe) -> dict[str, dict]:
    try:
        lista = cargar_fuentes_lista(raiz)
    except Exception as e:  # YAML roto o no-lista: error legible, no traceback
        inf.errores.append(f"fuentes/fuentes.yaml: no se pudo leer ({str(e).splitlines()[0]})")
        return {}
    vistas: dict[str, dict] = {}
    for f in lista:
        fid = str(f.get("id") or "").strip()
        etiqueta = f"fuentes/fuentes.yaml [{fid or '?'}]"
        for c in CAMPOS_FUENTE:
            if _vacio(f.get(c)):
                inf.errores.append(f"{etiqueta}: falta el campo '{c}'")
        if _vacio(f.get("doi")) and _vacio(f.get("url")):
            inf.errores.append(f"{etiqueta}: necesita 'doi' o 'url'")
        if f.get("tipo") and f["tipo"] not in VALORES["tipo_fuente"]:
            inf.errores.append(f"{etiqueta}: tipo '{f['tipo']}' no válido")
        if fid in vistas:
            inf.errores.append(f"{etiqueta}: id duplicado")
        elif fid:
            vistas[fid] = f
    return vistas


def _verificar_hechos(raiz: Path, fuentes: dict[str, dict], inf: Informe) -> set[str]:
    slugs: set[str] = set()
    verificados = pendientes = 0
    hechos = cargar_hechos(raiz)
    for h in hechos:
        r = _rel(h.ruta, raiz)
        slugs.add(h.slug)
        _verificar_slug(h, r, inf)
        if h.error:
            inf.errores.append(f"{r}: {h.error}")
            continue
        m = h.meta
        for c in CAMPOS_HECHO:
            if c not in m:
                inf.errores.append(f"{r}: falta el campo '{c}'")
        for c in ("estado", "confianza", "ia"):
            if c in m and m[c] not in VALORES[c]:
                inf.errores.append(f"{r}: {c} '{m[c]}' no válido ({' | '.join(sorted(VALORES[c]))})")
        ids = m.get("fuentes") or []
        if not isinstance(ids, list):
            inf.errores.append(f"{r}: 'fuentes' debe ser una lista de ids")
            ids = []
        if not ids:
            inf.errores.append(f"{r}: el hecho no tiene fuentes")
        for fid in ids:
            if str(fid) not in fuentes:
                inf.errores.append(f"{r} ({h.slug}): la fuente '{fid}' no existe en fuentes/fuentes.yaml")
        autor = str(m.get("autor") or "").strip()
        verif = str(m.get("verificado_por") or "").strip()
        if m.get("estado") in ("brote", "perenne"):
            if not verif:
                inf.errores.append(f"{r}: estado '{m['estado']}' exige verificado_por")
            elif verif == autor:
                inf.errores.append(f"{r}: verificado_por no puede ser el mismo autor ('{autor}')")
            elif _vacio(m.get("verificado_fecha")):
                inf.errores.append(f"{r}: falta verificado_fecha")
            else:
                verificados += 1
        if m.get("confianza") == "alta":
            tipos = [fuentes[str(f)].get("tipo") for f in ids if str(f) in fuentes]
            inst = sum(t in ("institucion", "base-de-datos") for t in tipos)
            if "articulo-revisado" not in tipos and inst < 2:
                inf.errores.append(
                    f"{r}: confianza 'alta' exige ≥1 articulo-revisado o ≥2 institucion/base-de-datos")
        if str(m.get("revision_humana", "")).strip() == "pendiente":
            pendientes += 1
            inf.avisos.append(f"{r}: revisión humana pendiente ({h.slug})")
    inf.conteos.update(hechos=len(hechos), hechos_verificados=verificados, revision_pendiente=pendientes)
    return slugs


def _verificar_mitos(raiz: Path, slugs: set[str], inf: Informe) -> None:
    mitos = cargar_mitos(raiz)
    for mi in mitos:
        r = _rel(mi.ruta, raiz)
        _verificar_slug(mi, r, inf)
        if mi.error:
            inf.errores.append(f"{r}: {mi.error}")
            continue
        m = mi.meta
        for c in CAMPOS_MITO:
            if _vacio(m.get(c)):
                inf.errores.append(f"{r}: falta el campo '{c}'")
        if m.get("veredicto") and m["veredicto"] not in VALORES["veredicto"]:
            inf.errores.append(f"{r}: veredicto '{m['veredicto']}' no válido")
        for s in m.get("hechos") or []:
            if nfc(str(s)) not in slugs:
                inf.errores.append(f"{r}: el hecho '{s}' no existe en hechos/")
    inf.conteos["mitos"] = len(mitos)


def _verificar_medios(raiz: Path, inf: Informe) -> None:
    columnas, filas = leer_registro(raiz)
    nc = 0
    if columnas and columnas != COLUMNAS_MEDIOS:
        faltan = [c for c in COLUMNAS_MEDIOS if c not in columnas]
        inf.errores.append(
            "medios/registro.csv: columnas faltantes o en otro orden"
            + (f" (faltan: {', '.join(faltan)})" if faltan else "")
            + ". ¿Se guardó con ';' en vez de ','?")
        inf.conteos.update(medios=0, no_comercial=0)
        return
    carpeta = Path(raiz) / "medios" / "fotos"
    en_disco = {nfc(p.name) for p in carpeta.iterdir() if p.is_file() and not p.name.startswith(".")} \
        if carpeta.is_dir() else set()
    registrados: set[str] = set()
    ids: set[str] = set()
    for i, f in enumerate(filas, start=2):
        mid = f.get("id") or f"fila {i}"
        e = f"medios/registro.csv [{mid}]"
        if mid in ids:
            inf.errores.append(f"{e}: id duplicado")
        ids.add(mid)
        for c in ("id", "tipo", "descripcion", "autor", "licencia", "atribucion",
                  "no_comercial", "generado_por_ia", "agregado_por", "fecha"):
            if not f.get(c):
                inf.errores.append(f"{e}: falta '{c}'")
        tipo = f.get("tipo", "")
        if tipo and tipo not in VALORES["tipo_medio"]:
            inf.errores.append(f"{e}: tipo '{tipo}' no válido")
        lic = f.get("licencia", "")
        if lic and not LICENCIA.match(lic):
            inf.errores.append(f"{e}: licencia '{lic}' no admitida (ver docs/licencias.md)")
        for c in ("no_comercial", "generado_por_ia"):
            if f.get(c) and f[c] not in VALORES["si_no"]:
                inf.errores.append(f"{e}: {c} debe ser 'si' o 'no'")
        es_nc = "-NC" in lic
        if es_nc and f.get("no_comercial") != "si":
            inf.errores.append(f"{e}: licencia no comercial exige no_comercial = si")
        if f.get("no_comercial") == "si":
            nc += 1
        if "-ND" in lic:
            inf.avisos.append(f"{e}: licencia ND, usar solo sin modificar")
        if tipo == "video" and not f.get("fuente_url"):
            inf.errores.append(f"{e}: un video necesita fuente_url")
        if tipo in ("foto", "ilustracion"):
            archivo = nfc(f.get("archivo", ""))
            if not archivo:
                inf.errores.append(f"{e}: falta 'archivo'")
            else:
                registrados.add(archivo)
                if archivo not in en_disco:
                    inf.errores.append(f"{e}: el archivo medios/fotos/{archivo} no existe")
        rev = f.get("revisado_por", "")
        if rev and rev == f.get("agregado_por"):
            inf.errores.append(f"{e}: revisado_por no puede ser quien lo agregó")
    for nombre in sorted(en_disco - registrados):
        inf.errores.append(f"medios/fotos/{nombre}: archivo sin renglón en medios/registro.csv")
    inf.conteos.update(medios=len(filas), no_comercial=nc)


def verificar(raiz: Path) -> Informe:
    raiz = Path(raiz)
    inf = Informe()
    fuentes = _verificar_fuentes(raiz, inf)
    slugs = _verificar_hechos(raiz, fuentes, inf)
    _verificar_mitos(raiz, slugs, inf)
    _verificar_medios(raiz, inf)
    return inf


def _listar_nc(raiz: Path) -> list[str]:
    try:
        _, filas = leer_registro(raiz)
    except Exception:
        return []
    return [f"{f.get('id')} — {f.get('descripcion')}" for f in filas if f.get("no_comercial") == "si"]


def main(argv: list[str]) -> int:
    raiz = Path(argv[1]) if len(argv) > 1 else Path(".")
    inf = verificar(raiz)
    for e in inf.errores:
        print(f"✗ {e}")
    for a in inf.avisos:
        print(f"! {a}")
    c = inf.conteos
    print("\nCorpus:")
    print(f"  hechos: {c.get('hechos', 0)} (verificados {c.get('hechos_verificados', 0)} / meta {METAS['hechos_verificados']})")
    print(f"  medios: {c.get('medios', 0)} / meta {METAS['medios']}  (no comerciales: {c.get('no_comercial', 0)})")
    print(f"  mitos: {c.get('mitos', 0)} / meta {METAS['mitos']}")
    print(f"  revisión humana pendiente: {c.get('revision_pendiente', 0)}")
    nc = _listar_nc(raiz)
    if nc:
        print("\nMedios no comerciales (revisar si algún canal se monetiza):")
        for x in nc:
            print(f"  - {x}")
    print("\n" + ("✗ Hay errores." if inf.errores else "OK — el corpus está sano."))
    return 1 if inf.errores else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
