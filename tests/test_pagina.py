from pagina import generar_html


def test_contiene_cada_hecho(corpus_minimo):
    html = generar_html(corpus_minimo.raiz)
    assert "El gallipato saca las costillas por la piel" in html


def test_muestra_licencia_y_atribucion(corpus_minimo):
    html = generar_html(corpus_minimo.raiz)
    assert "CC BY 4.0" in html
    assert "por Ana, Wikimedia Commons" in html


def test_escapa_html(corpus_minimo, hecho_meta):
    hecho_meta["titulo"] = 'Costillas <script>&"x"'
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    html = generar_html(corpus_minimo.raiz)
    assert "<script>" not in html
    assert "Costillas &lt;script&gt;&amp;" in html


def test_marca_nc(corpus_minimo, medio):
    medio.update(licencia="CC BY-NC 4.0", no_comercial="si")
    corpus_minimo.escribir_medios([medio])
    assert "No comercial" in generar_html(corpus_minimo.raiz)


def test_muestra_mito_y_pendientes(corpus_minimo):
    html = generar_html(corpus_minimo.raiz)
    assert "Las costillas están envenenadas" in html
    assert "matizado" in html
    assert "GP-001" in html and "GP-000" not in html


def test_revision_pendiente_visible(corpus_minimo, hecho_meta):
    hecho_meta["revision_humana"] = "pendiente"
    corpus_minimo.escribir_hecho("costillas", hecho_meta)
    assert "Revisión humana pendiente" in generar_html(corpus_minimo.raiz)
