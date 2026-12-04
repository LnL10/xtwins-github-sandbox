from pytest_bdd import given, parsers, then, when
from pages.catalogo import Catalogo
from pages.catalogo_computadores import CatalogoComputadores
from pages.catalogo_promocoes import CatalogoPromocoes


@when('abro a página "Catálogo"')
def abro_pagina_catalogo(page, app_url):
    Catalogo(page, app_url).abrir_catalogo()


@when(parsers.parse('pesquiso por "{termo_pesquisa}" no campo "pesquisa de produtos"'))
def pesquiso_produtos(page, app_url, termo_pesquisa):
    Catalogo(page, app_url).pesquisar_produtos(termo_pesquisa)


@then('é apresentado o produto "Auscultadores SilêncioPro"')
def produto_silenciopro_apresentado(page, app_url):
    Catalogo(page, app_url).verificar_produto_apresentado()


@when('seleciono "Promoções" na navegação da loja')
def seleciono_promocoes(page, app_url):
    Catalogo(page, app_url).selecionar_promocoes()


@then('é apresentada a página "Promoções" com produtos em promoção')
def pagina_promocoes_apresentada_com_produtos(page, app_url):
    CatalogoPromocoes(page, app_url).verificar_pagina_promocoes_e_produto_1()
    CatalogoPromocoes(page, app_url).verificar_pagina_promocoes_e_produto_2()


@then(parsers.parse('são apresentados até "{limite}" cartões de produto nessa página'))
def cartoes_produto_limitados(page, app_url, limite):
    Catalogo(page, app_url).verificar_limite_cartoes(limite)


@when(parsers.parse('defino a avaliação mínima como "{avaliacao_minima}" nos "filtros de avaliação mínima"'))
def defino_avaliacao_minima(page, app_url, avaliacao_minima):
    Catalogo(page, app_url).definir_avaliacao_minima(avaliacao_minima)


@when('aplico os filtros')
def aplico_filtros(page, app_url):
    Catalogo(page, app_url).aplicar_filtros()


@then(parsers.parse('os produtos apresentados têm uma avaliação igual ou superior a "{avaliacao_minima}"'))
def produtos_com_avaliacao_minima(page, app_url, avaliacao_minima):
    Catalogo(page, app_url).verificar_avaliacao_minima(avaliacao_minima)


@when('seleciono a categoria "Computadores" nos "filtros de categoria"')
def seleciono_categoria(page, app_url):
    Catalogo(page, app_url).selecionar_categoria()


@then('o catálogo apresenta apenas produtos da categoria "Computadores"')
def catalogo_apresenta_apenas_categoria(page, app_url):
    CatalogoComputadores(page, app_url).verificar_categoria_computadores()


@when('seleciono "em stock" nos "filtros de stock"')
def seleciono_produtos_em_stock(page, app_url):
    Catalogo(page, app_url).selecionar_apenas_produtos_com_stock()


@then('é apresentado o catálogo "Catálogo" com produtos que correspondem ao filtro de stock aplicado')
def catalogo_com_filtro_stock_apresentado(page, app_url):
    Catalogo(page, app_url).verificar_catalogo_com_filtro_stock()


@when('avanço para a página seguinte através da "paginação"')
def avanco_pagina_seguinte(page, app_url):
    Catalogo(page, app_url).avancar_paginacao()


@then(parsers.parse('são apresentados até {limite:d} produtos no "Catálogo"'))
def produtos_limitados_no_catalogo(page, app_url, limite):
    Catalogo(page, app_url).verificar_limite_cartoes(limite)
