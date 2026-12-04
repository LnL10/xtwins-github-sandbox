import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class CatalogoPromocoes:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def verificar_pagina_promocoes_e_produto_1(self):
        url = urljoin(self.app_url, '/xtwins-github-sandbox/catalogo.html?promocoes=1')
        expect(self.page).to_have_url(re.compile(re.escape(url) + r"/?(?:[?#].*)?$"))

    def verificar_pagina_promocoes_e_produto_2(self):
        target = self.page.get_by_role("link", name="Portátil Aurora Book 14", exact=True)
        expect(target).to_be_visible()
