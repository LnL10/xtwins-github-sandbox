Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-271
Scenario: Pesquisar produtos por vários termos
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And pesquiso por "Auscultadores SilêncioPro" no campo "pesquisa de produtos"
  Then é apresentado o produto "Auscultadores SilêncioPro"