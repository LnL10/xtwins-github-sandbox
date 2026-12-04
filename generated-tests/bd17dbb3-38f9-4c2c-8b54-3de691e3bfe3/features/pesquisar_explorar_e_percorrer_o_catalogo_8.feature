Feature: Pesquisar, explorar e percorrer o catálogo

@XTW-279
Scenario: Avançar para outra página do catálogo
  Given o utilizador está autenticado como "cliente"
  When abro a página "Catálogo"
  And pesquiso por "a" no campo "pesquisa de produtos"
  And avanço para a página seguinte através da "paginação"
  Then são apresentados até 12 produtos no "Catálogo"
  And são apresentados até "12" cartões de produto nessa página