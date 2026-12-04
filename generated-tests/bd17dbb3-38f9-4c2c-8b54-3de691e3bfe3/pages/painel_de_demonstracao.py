import re
from urllib.parse import urljoin

from playwright.sync_api import expect


class PainelDeDemonstracao:
    def __init__(self, page, app_url):
        self.page = page
        self.app_url = app_url

    def abrir_painel_demonstracao(self):
        self.page.goto(urljoin(self.app_url, '/xtwins-github-sandbox/demo.html'))

    def verificar_informacoes_disponiveis_1(self):
        target = self.page.get_by_role("table")
        expect(target).to_be_visible()

    def verificar_informacoes_disponiveis_2(self):
        target = self.page.get_by_text("4242 4242 4242 4242", exact=True)
        expect(target).to_be_visible()

    def verificar_informacoes_disponiveis_3(self):
        target = self.page.get_by_text("AURORA10", exact=True)
        expect(target).to_be_visible()
