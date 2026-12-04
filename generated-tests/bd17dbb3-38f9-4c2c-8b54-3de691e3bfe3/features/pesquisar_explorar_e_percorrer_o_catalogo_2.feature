Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-267
Scenario: Navegar para as promoções
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And seleciono "Promoções" na navegação da loja
  Then é apresentada a página "Promoções" com produtos em promoção