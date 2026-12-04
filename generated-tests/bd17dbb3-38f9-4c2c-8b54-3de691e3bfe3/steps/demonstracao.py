from pytest_bdd import given, parsers, then, when
from pages.painel_de_demonstracao import PainelDeDemonstracao


@when('abro a página "Painel de demonstração"')
def abro_painel_demonstracao(page, app_url):
    PainelDeDemonstracao(page, app_url).abrir_painel_demonstracao()


@then('no "Painel de demonstração" estão disponíveis para consulta a "tabela de contas de teste", "cartões" e "códigos promocionais"')
def painel_demonstracao_disponibiliza_informacoes(page, app_url):
    PainelDeDemonstracao(page, app_url).verificar_informacoes_disponiveis_1()
    PainelDeDemonstracao(page, app_url).verificar_informacoes_disponiveis_2()
    PainelDeDemonstracao(page, app_url).verificar_informacoes_disponiveis_3()
