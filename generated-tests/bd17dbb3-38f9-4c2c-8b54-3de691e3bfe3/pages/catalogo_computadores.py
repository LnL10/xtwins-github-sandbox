import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class CatalogoComputadores:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def verificar_categoria_computadores(self):
        target = self.page.get_by_role("heading", name="Computadores", exact=True)
        expect(target).to_be_visible()
