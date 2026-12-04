Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-266
Scenario: Pesquisar sem diferenças de maiúsculas ou acentos
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And pesquiso por "SILENCIOPRO" no campo "pesquisa de produtos"
  Then é apresentado o produto "Auscultadores SilêncioPro"