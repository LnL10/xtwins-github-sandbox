Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-273
Scenario: Filtrar produtos por categoria
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And seleciono a categoria "Computadores" nos "filtros de categoria"
  And aplico os filtros
  Then o catálogo apresenta apenas produtos da categoria "Computadores"