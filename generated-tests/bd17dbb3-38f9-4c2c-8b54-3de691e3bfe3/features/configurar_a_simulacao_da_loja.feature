Feature: Configurar a simulação da loja

@XTW-351
Scenario: Consultar os dados de teste disponíveis
  Given o utilizador está autenticado como "cliente"
  When abro a página "Painel de demonstração"
  Then no "Painel de demonstração" estão disponíveis para consulta a "tabela de contas de teste", "cartões" e "códigos promocionais"