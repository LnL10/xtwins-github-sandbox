import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class PaginaDoProduto:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def abrir_pagina_produto(self):
        self.page.goto(urljoin(self.app_url, '/xtwins-github-sandbox/produto.html?id=105'))

    def tentar_adicionar_sem_escolher_armazenamento(self):
        target = self.page.get_by_role("button", name="Adicionar ao carrinho", exact=True)
        target.click()
