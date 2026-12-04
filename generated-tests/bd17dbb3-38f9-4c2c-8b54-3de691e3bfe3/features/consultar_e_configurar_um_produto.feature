Feature: Consultar e configurar um produto

@XTW-282
Scenario: Impedir a adição sem escolher uma opção
  Given o utilizador está autenticado como "cliente"
  When abro a página "Carrinho"
  And consulto o conteúdo apresentado em "Carrinho" antes da tentativa
  And abro a página "Página do produto"
  And tento adicionar o produto através do "botão para adicionar ao carrinho" sem escolher uma opção de "armazenamento"
  And abro novamente a página "Carrinho"
  Then o conteúdo apresentado em "Carrinho" é igual ao observado antes da tentativa