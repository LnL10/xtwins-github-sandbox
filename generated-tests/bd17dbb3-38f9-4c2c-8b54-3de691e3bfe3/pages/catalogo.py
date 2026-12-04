import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class Catalogo:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def abrir_catalogo(self):
        self.page.goto(urljoin(self.app_url, '/xtwins-github-sandbox/catalogo.html'))

    def pesquisar_produtos(self, valor_0):
        target = self.page.get_by_role("searchbox", name="Pesquisar produtos", exact=True)
        target.fill(valor_0)

    def verificar_produto_apresentado(self):
        target = self.page.get_by_role("link", name="Auscultadores SilêncioPro", exact=True)
        expect(target).to_be_visible()

    def selecionar_promocoes(self):
        target = self.page.get_by_role("link", name="Promoções", exact=True)
        target.click()

    def verificar_limite_cartoes(self, valor_0):
        target = self.page.get_by_role("article")
        expect(target).to_have_count(int(valor_0))

    def definir_avaliacao_minima(self, valor_0):
        target = self.page.get_by_role("combobox", name="Avaliação mínima", exact=True)
        target.select_option(value=valor_0)

    def aplicar_filtros(self):
        target = self.page.get_by_role("button", name="Aplicar filtros", exact=True)
        target.click()

    def verificar_avaliacao_minima(self, valor_0):
        target = self.page.get_by_role("region")
        expect(target).to_contain_text(valor_0)

    def selecionar_categoria(self):
        target = self.page.get_by_role("radio", name="Computadores", exact=True)
        target.check()

    def selecionar_apenas_produtos_com_stock(self):
        target = self.page.get_by_role("checkbox", name="Só produtos com stock", exact=True)
        target.check()

    def verificar_catalogo_com_filtro_stock(self):
        url = urljoin(self.app_url, '/xtwins-github-sandbox/catalogo.html')
        expect(self.page).to_have_url(re.compile(re.escape(url) + r"/?(?:[?#].*)?$"))

    def avancar_paginacao(self):
        target = self.page.get_by_role("link", name="Seguinte", exact=True)
        target.click()
