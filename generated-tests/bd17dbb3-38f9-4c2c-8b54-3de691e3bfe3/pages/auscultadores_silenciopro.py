import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class AuscultadoresSilencioPro:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def abrir_pagina_auscultadores(self):
        self.page.goto(urljoin(self.app_url, '/xtwins-github-sandbox/produto.html?id=109'))

    def verificar_detalhes_auscultadores_1(self):
        target = self.page.get_by_role("group", name="Imagens do produto", exact=True)
        expect(target).to_be_visible()

    def verificar_detalhes_auscultadores_2(self):
        target = self.page.get_by_text("279,00 € 349,00 €", exact=True)
        expect(target).to_be_visible()

    def verificar_detalhes_auscultadores_3(self):
        target = self.page.get_by_text("Em stock", exact=True)
        expect(target).to_be_visible()

    def verificar_detalhes_auscultadores_4(self):
        target = self.page.get_by_role("group", name="Cor", exact=True)
        expect(target).to_be_visible()

    def verificar_detalhes_auscultadores_5(self):
        target = self.page.get_by_role("spinbutton", name="Quantidade", exact=True)
        expect(target).to_be_visible()

    def verificar_separadores_e_produtos_relacionados_1(self):
        target = self.page.get_by_role("tab", name="Descrição", exact=True)
        expect(target).to_be_visible()

    def verificar_separadores_e_produtos_relacionados_2(self):
        target = self.page.get_by_role("tab", name="Especificações", exact=True)
        expect(target).to_be_visible()

    def verificar_separadores_e_produtos_relacionados_3(self):
        target = self.page.get_by_role("tab", name="Avaliações (1)", exact=True)
        expect(target).to_be_visible()

    def verificar_separadores_e_produtos_relacionados_4(self):
        target = self.page.get_by_role("heading", name="Produtos relacionados", exact=True)
        expect(target).to_be_visible()
