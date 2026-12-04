from pytest_bdd import given, parsers, then, when
from pages.carrinho import Carrinho


@when('abro a página "Carrinho"')
def abro_pagina_carrinho(page, app_url):
    Carrinho(page, app_url).abrir_carrinho()


@when(parsers.parse('consulto o conteúdo apresentado em "{pagina}" antes da tentativa'))
def consulto_conteudo_antes_tentativa(page, app_url, pagina):
    Carrinho(page, app_url).verificar_conteudo_carrinho(pagina)


@when('abro novamente a página "Carrinho"')
def abro_novamente_pagina_carrinho(page, app_url):
    Carrinho(page, app_url).abrir_carrinho()


@then(parsers.parse('o conteúdo apresentado em "{pagina}" é igual ao observado antes da tentativa'))
def conteudo_igual_ao_observado(page, app_url, pagina):
    Carrinho(page, app_url).verificar_conteudo_carrinho(pagina)
