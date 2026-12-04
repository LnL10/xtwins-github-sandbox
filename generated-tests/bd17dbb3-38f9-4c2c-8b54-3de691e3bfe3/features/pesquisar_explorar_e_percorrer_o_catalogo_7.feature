Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-275
Scenario: Filtrar produtos por disponibilidade em stock
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And seleciono "em stock" nos "filtros de stock"
  And aplico os filtros
  Then é apresentado o catálogo "Catálogo" com produtos que correspondem ao filtro de stock aplicado