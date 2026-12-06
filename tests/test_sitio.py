from sitio import construir


def _repo(corpus):
    r = corpus.raiz
    (r / "METODO.md").write_text("# Método de prueba\n\nTexto con <b>html</b>.\n", encoding="utf-8")
    (r / "productos/01-blog").mkdir(parents=True)
    (r / "productos/01-blog/README.md").write_text("# Post de blog\n\nHola.\n", encoding="utf-8")
    return r


def test_construye_portada_metodo_y_productos(corpus_minimo, tmp_path):
    r = _repo(corpus_minimo)
    salida = tmp_path / "_site"
    construir(r, salida)
    portada = (salida / "index.html").read_text(encoding="utf-8")
    assert "Método de prueba" in portada
    assert 'href="productos/01-blog/"' in portada
    assert "Post de blog" in (salida / "productos/01-blog/index.html").read_text(encoding="utf-8")
    assert "El gallipato saca las costillas" in (salida / "corpus.html").read_text(encoding="utf-8")


def test_portada_enlaza_corpus(corpus_minimo, tmp_path):
    construir(_repo(corpus_minimo), tmp_path / "_site")
    assert 'href="corpus.html"' in (tmp_path / "_site/index.html").read_text(encoding="utf-8")


def test_imagen_de_medios_se_ve_desde_un_producto(corpus_minimo, tmp_path):
    r = _repo(corpus_minimo)
    (r / "productos/01-blog/README.md").write_text(
        "# Post\n\n![foto](../../medios/fotos/gallipato.jpg)\n", encoding="utf-8")
    salida = tmp_path / "_site"
    construir(r, salida)
    html = (salida / "productos/01-blog/index.html").read_text(encoding="utf-8")
    assert 'src="../../medios/fotos/gallipato.jpg"' in html
    assert (salida / "medios/fotos/gallipato.jpg").exists()
