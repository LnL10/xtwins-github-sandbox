Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-270
Scenario: Apresentar até 12 produtos numa página do catálogo
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And pesquiso por "a" no campo "pesquisa de produtos"
  Then são apresentados até "12" cartões de produto nessa página