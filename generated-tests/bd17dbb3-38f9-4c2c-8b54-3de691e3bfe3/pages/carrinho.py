import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class Carrinho:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def abrir_carrinho(self):
        self.page.goto(urljoin(self.app_url, '/xtwins-github-sandbox/carrinho.html'))

    def verificar_conteudo_carrinho(self, valor_0):
        target = self.page.get_by_text("O seu carrinho está vazio.", exact=True)
        expect(target).to_be_visible()
        observed = getattr(self.page, "_cart_content_before_attempt", None)
        if observed is None:
            self.page._cart_content_before_attempt = target.inner_text()
        else:
            expect(target).to_have_text(observed)
