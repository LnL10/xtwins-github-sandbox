Feature: Consultar e configurar um produto

@XTW-284
Scenario: Consultar os detalhes de um produto ativo
  Given o utilizador está autenticado como "cliente"
  When abro a página "Auscultadores SilêncioPro"
  Then a página "Auscultadores SilêncioPro" apresenta "imagens", "preços", "stock", "escolha de cor" e "quantidade"
  And posso consultar os "separadores de descrição, especificações e avaliações" e os "produtos relacionados"