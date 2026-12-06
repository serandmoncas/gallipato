import unicodedata

from verificar import verificar


def errores(c):
    return verificar(c.raiz).errores


def test_corpus_minimo_pasa(corpus_minimo):
    inf = verificar(corpus_minimo.raiz)
    assert inf.errores == []
    assert inf.conteos["hechos"] == 1
    assert inf.conteos["hechos_verificados"] == 1
    assert inf.conteos["medios"] == 1
    assert inf.conteos["mitos"] == 1


def test_falta_campo_en_hecho(corpus_minimo, hecho_meta):
    del hecho_meta["confianza"]
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    errs = errores(corpus_minimo)
    assert any("hechos/costillas.md" in e and "confianza" in e for e in errs)


def test_valor_invalido(corpus_minimo, hecho_meta):
    hecho_meta["estado"] = "maduro"
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    assert any("maduro" in e for e in errores(corpus_minimo))


def test_frontmatter_roto_es_error_legible(corpus_minimo):
    (corpus_minimo.raiz / "hechos/roto.md").write_text("---\ntitulo: [sin cerrar\n---\nx\n", encoding="utf-8")
    errs = errores(corpus_minimo)
    assert any("hechos/roto.md" in e for e in errs)


def test_sin_frontmatter_es_error(corpus_minimo):
    (corpus_minimo.raiz / "hechos/plano.md").write_text("Solo texto\n", encoding="utf-8")
    assert any("hechos/plano.md" in e for e in errores(corpus_minimo))


def test_brote_sin_verificador(corpus_minimo, hecho_meta):
    hecho_meta["verificado_por"] = ""
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    assert any("verificado_por" in e for e in errores(corpus_minimo))


def test_semilla_sin_verificador_pasa(corpus_minimo, hecho_meta):
    hecho_meta.update(estado="semilla", verificado_por="", verificado_fecha="")
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    inf = verificar(corpus_minimo.raiz)
    assert inf.errores == []
    assert inf.conteos["hechos_verificados"] == 0


def test_autoverificacion(corpus_minimo, hecho_meta):
    hecho_meta["verificado_por"] = hecho_meta["autor"]
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    assert any("autor" in e and "verificado_por" in e for e in errores(corpus_minimo))


def test_confianza_alta_sin_respaldo(corpus_minimo, hecho_meta):
    hecho_meta["fuentes"] = ["blogx"]
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    assert any("confianza" in e and "alta" in e for e in errores(corpus_minimo))


def test_fuente_inexistente(corpus_minimo, hecho_meta):
    hecho_meta["fuentes"] = ["heis2009"]
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    assert any("heis2009" in e and "costillas" in e for e in errores(corpus_minimo))


def test_licencia_no_admitida(corpus_minimo, medio):
    medio["licencia"] = "Todos los derechos reservados"
    corpus_minimo.escribir_medios([medio])
    assert any("m001" in e and "licencia" in e for e in errores(corpus_minimo))


def test_nc_sin_marca(corpus_minimo, medio):
    medio["licencia"] = "CC BY-NC 4.0"
    corpus_minimo.escribir_medios([medio])
    assert any("m001" in e and "no_comercial" in e for e in errores(corpus_minimo))


def test_nc_marcado_se_lista(corpus_minimo, medio):
    medio.update(licencia="CC BY-NC 4.0", no_comercial="si")
    corpus_minimo.escribir_medios([medio])
    inf = verificar(corpus_minimo.raiz)
    assert inf.errores == []
    assert inf.conteos["no_comercial"] == 1


def test_nd_avisa(corpus_minimo, medio):
    medio["licencia"] = "CC BY-ND 4.0"
    corpus_minimo.escribir_medios([medio])
    inf = verificar(corpus_minimo.raiz)
    assert inf.errores == []
    assert any("sin modificar" in a for a in inf.avisos)


def test_foto_no_registrada(corpus_minimo):
    (corpus_minimo.raiz / "medios/fotos/huerfana.jpg").write_bytes(b"x")
    assert any("huerfana.jpg" in e for e in errores(corpus_minimo))


def test_foto_registrada_no_existe(corpus_minimo):
    (corpus_minimo.raiz / "medios/fotos/gallipato.jpg").unlink()
    assert any("gallipato.jpg" in e for e in errores(corpus_minimo))


def test_archivo_con_tilde_nfd_coincide(corpus_minimo, medio):
    (corpus_minimo.raiz / "medios/fotos/gallipato.jpg").unlink()
    nombre_nfc = "cañada.jpg"
    (corpus_minimo.raiz / "medios/fotos" / unicodedata.normalize("NFD", nombre_nfc)).write_bytes(b"x")
    medio["archivo"] = nombre_nfc
    corpus_minimo.escribir_medios([medio])
    assert errores(corpus_minimo) == []


def test_csv_con_bom_se_lee(corpus_minimo, medio):
    corpus_minimo.escribir_medios([medio], encoding="utf-8-sig")
    assert errores(corpus_minimo) == []


def test_csv_con_punto_y_coma_reporta_columnas(corpus_minimo):
    ruta = corpus_minimo.raiz / "medios/registro.csv"
    ruta.write_text(ruta.read_text(encoding="utf-8").replace(",", ";"), encoding="utf-8")
    assert any("columnas" in e for e in errores(corpus_minimo))


def test_video_sin_url(corpus_minimo, medio):
    medio.update(id="m002", archivo="", tipo="video", fuente_url="")
    corpus_minimo.escribir_medios([dict(corpus_minimo_medio()), medio])
    assert any("m002" in e and "fuente_url" in e for e in errores(corpus_minimo))


def test_ids_duplicados_en_medios(corpus_minimo, medio):
    otro = dict(medio, archivo="", tipo="video")
    corpus_minimo.escribir_medios([medio, otro])
    assert any("m001" in e and "duplicado" in e for e in errores(corpus_minimo))


def test_ids_duplicados_en_fuentes(corpus_minimo):
    ruta = corpus_minimo.raiz / "fuentes/fuentes.yaml"
    texto = ruta.read_text(encoding="utf-8")
    ruta.write_text(texto + texto.split("- id: blogx")[0], encoding="utf-8")
    assert any("heiss2010" in e and "duplicado" in e for e in errores(corpus_minimo))


def test_hecho_sin_fuentes_es_error(corpus_minimo, hecho_meta):
    (corpus_minimo.raiz / "fuentes/fuentes.yaml").write_text("# comentario\n[]\n", encoding="utf-8")
    hecho_meta.update(fuentes=[], estado="semilla", verificado_por="", confianza="baja")
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    errs = errores(corpus_minimo)
    assert any("fuentes" in e and "costillas" in e for e in errs)  # un hecho sin fuentes es error


def test_mito_apunta_a_hecho_inexistente(corpus_minimo):
    meta = {
        "afirmacion": "x", "visto_en": "y", "veredicto": "falso",
        "hechos": ["no-existe"], "autor": "agente-sergio",
    }
    corpus_minimo.escribir_mito("otro", meta)
    assert any("no-existe" in e for e in errores(corpus_minimo))


def test_revision_pendiente_se_cuenta(corpus_minimo, hecho_meta):
    hecho_meta["revision_humana"] = "pendiente"
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    inf = verificar(corpus_minimo.raiz)
    assert inf.errores == []
    assert inf.conteos["revision_pendiente"] == 1
    assert any("costillas" in a for a in inf.avisos)


def test_corpus_vacio_pasa(tmp_path):
    (tmp_path / "fuentes").mkdir()
    (tmp_path / "fuentes/fuentes.yaml").write_text("[]\n", encoding="utf-8")
    (tmp_path / "medios/fotos").mkdir(parents=True)
    (tmp_path / "medios/fotos/.gitkeep").write_text("")
    (tmp_path / "medios/registro.csv").write_text(
        "id,archivo,tipo,descripcion,autor,fuente_url,licencia,atribucion,usos_permitidos,"
        "no_comercial,generado_por_ia,agregado_por,revisado_por,fecha\n", encoding="utf-8")
    for d in ("hechos", "mitos"):
        (tmp_path / d).mkdir()
        (tmp_path / d / ".gitkeep").write_text("")
    inf = verificar(tmp_path)
    assert inf.errores == []
    assert inf.conteos["hechos"] == 0


def corpus_minimo_medio():
    from conftest import MEDIO
    return MEDIO


def test_slug_invalido(corpus_minimo, hecho_meta):
    corpus_minimo.escribir_hecho("Costillas_Ñandú", hecho_meta)
    assert any("Costillas_Ñandú" in e and "slug" in e for e in errores(corpus_minimo))


def test_slug_de_mito_invalido(corpus_minimo):
    from conftest import MITO_META
    corpus_minimo.escribir_mito("mito con espacios", dict(MITO_META))
    assert any("mito con espacios" in e and "slug" in e for e in errores(corpus_minimo))


def test_licencia_version_2_5_se_admite(corpus_minimo, medio):
    medio["licencia"] = "CC BY-SA 2.5"
    corpus_minimo.escribir_medios([medio])
    assert errores(corpus_minimo) == []


def test_licencia_version_inexistente(corpus_minimo, medio):
    medio["licencia"] = "CC BY 3.5"
    corpus_minimo.escribir_medios([medio])
    assert any("m001" in e and "licencia" in e for e in errores(corpus_minimo))
