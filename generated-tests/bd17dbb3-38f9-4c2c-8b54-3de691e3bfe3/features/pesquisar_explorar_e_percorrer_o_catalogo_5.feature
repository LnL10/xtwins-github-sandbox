Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-272
Scenario: Filtrar produtos por avaliação mínima
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And defino a avaliação mínima como "4" nos "filtros de avaliação mínima"
  And aplico os filtros
  Then os produtos apresentados têm uma avaliação igual ou superior a "4"