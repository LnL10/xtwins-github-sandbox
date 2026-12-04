from pytest_bdd import given, parsers, then, when
from pages.auscultadores_silenciopro import AuscultadoresSilencioPro
from pages.pagina_do_produto import PaginaDoProduto


@when('abro a página "Página do produto"')
def abro_pagina_produto(page, app_url):
    PaginaDoProduto(page, app_url).abrir_pagina_produto()


@when('tento adicionar o produto através do "botão para adicionar ao carrinho" sem escolher uma opção de "armazenamento"')
def tento_adicionar_produto_sem_escolher_armazenamento(page, app_url):
    PaginaDoProduto(page, app_url).tentar_adicionar_sem_escolher_armazenamento()


@when('abro a página "Auscultadores SilêncioPro"')
def abro_pagina_auscultadores_silenciopro(page, app_url):
    AuscultadoresSilencioPro(page, app_url).abrir_pagina_auscultadores()


@then('a página "Auscultadores SilêncioPro" apresenta "imagens", "preços", "stock", "escolha de cor" e "quantidade"')
def pagina_auscultadores_apresenta_detalhes(page, app_url):
    AuscultadoresSilencioPro(page, app_url).verificar_detalhes_auscultadores_1()
    AuscultadoresSilencioPro(page, app_url).verificar_detalhes_auscultadores_2()
    AuscultadoresSilencioPro(page, app_url).verificar_detalhes_auscultadores_3()
    AuscultadoresSilencioPro(page, app_url).verificar_detalhes_auscultadores_4()
    AuscultadoresSilencioPro(page, app_url).verificar_detalhes_auscultadores_5()


@then('posso consultar os "separadores de descrição, especificações e avaliações" e os "produtos relacionados"')
def consulto_separadores_e_produtos_relacionados(page, app_url):
    AuscultadoresSilencioPro(page, app_url).verificar_separadores_e_produtos_relacionados_1()
    AuscultadoresSilencioPro(page, app_url).verificar_separadores_e_produtos_relacionados_2()
    AuscultadoresSilencioPro(page, app_url).verificar_separadores_e_produtos_relacionados_3()
    AuscultadoresSilencioPro(page, app_url).verificar_separadores_e_produtos_relacionados_4()
