# Testes automatizados (pytest-bdd + Playwright)

Pacote gerado pelo test-automator: um ficheiro `.feature` por caso de teste, as step definitions em `steps/`,
as páginas e locators em `pages/` e a configuração do browser em `conftest.py`.

## Cenários cobertos

- Pesquisar sem diferenças de maiúsculas ou acentos (`features/pesquisar_explorar_e_percorrer_o_catalogo.feature`)
- Navegar para as promoções (`features/pesquisar_explorar_e_percorrer_o_catalogo_2.feature`)
- Apresentar até 12 produtos numa página do catálogo (`features/pesquisar_explorar_e_percorrer_o_catalogo_3.feature`)
- Pesquisar produtos por vários termos (`features/pesquisar_explorar_e_percorrer_o_catalogo_4.feature`)
- Filtrar produtos por avaliação mínima (`features/pesquisar_explorar_e_percorrer_o_catalogo_5.feature`)
- Filtrar produtos por categoria (`features/pesquisar_explorar_e_percorrer_o_catalogo_6.feature`)
- Filtrar produtos por disponibilidade em stock (`features/pesquisar_explorar_e_percorrer_o_catalogo_7.feature`)
- Avançar para outra página do catálogo (`features/pesquisar_explorar_e_percorrer_o_catalogo_8.feature`)
- Impedir a adição sem escolher uma opção (`features/consultar_e_configurar_um_produto.feature`)
- Consultar os detalhes de um produto ativo (`features/consultar_e_configurar_um_produto_2.feature`)
- Consultar os dados de teste disponíveis (`features/configurar_a_simulacao_da_loja.feature`)

## Cenários saltados

- Confirmar que um produto desativado não é apresentado na loja: O passo «existe um produto desativado na loja» não identifica qual é o produto. Sem essa informação, não é possível preparar os dados nem pesquisar o produto ou abrir a respetiva página.
- Identificar o código VERAO2026 como expirado: O passo «o código é validado» descreve uma validação do sistema, mas não indica uma ação na interface nem algo que o browser apresente e que possa ser verificado.
- Remover o desconto quando o carrinho deixa de cumprir o valor mínimo: O passo «o total do carrinho é recalculado» descreve um processamento da aplicação, não uma ação do utilizador nem uma verificação explícita de algo apresentado no browser.
- Consultar preços em euros e o IVA incluído: O passo «consulto os preços e o resumo do carrinho» pressupõe que existam artigos no carrinho, mas os passos não especificam quais nem preparam esse estado. Assim, não fica definido que preços e resumo devem ser apresentados.
- Regressar ao pagamento quando o pagamento por cartão é recusado: Os passos «o pagamento por "cartão" é recusado» e «o sistema trata a recusa» dependem do processamento do pagamento pelo sistema, não de uma ação do utilizador no browser nem de uma verificação do que o browser apresenta.
- Confirmar uma encomenda paga por cartão: O passo «When a encomenda é criada» descreve um evento do sistema, não uma ação do utilizador no browser. Além disso, os passos não identificam os artigos nem a quantidade da encomenda, pelo que não é possível preparar os dados necessários nem verificar a redução do stock.
- Confirmar uma encomenda paga por MB WAY: O passo «a encomenda é confirmada com pagamento por "MB WAY"» depende de um sistema de pagamento externo, que não pode ser conduzido ou verificado apenas através do browser.
- Apresentar apenas os últimos quatro dígitos do cartão: O passo «os dados do cartão estão associados ao pagamento» pressupõe um pagamento e um cartão não identificados e não indica uma ação de interface para preparar ou verificar essa associação.
- Não criar a encomenda com quantidades acima do stock disponível: Os passos «o stock disponível diminui durante o checkout» e «o sistema verifica novamente o stock antes de criar a encomenda» descrevem alterações e verificações internas que não são ações executáveis nem observáveis na interface do browser.
- Recusar o início de sessão de uma conta bloqueada e terminar a sessão aberta: O passo «Given que a conta está bloqueada pelo gestor e tem uma sessão aberta» depende de uma conta não identificada e de um estado prévio que os passos não definem. O browser não consegue preparar nem confirmar, por si só, que essa conta foi bloqueada pelo gestor e tem uma sessão aberta.
- Cancelar uma encomenda elegível e devolver o stock no estado "<estado>": O passo «tenho uma encomenda associada à conta no estado "<estado>"» não identifica a encomenda nem os produtos e unidades associados. Sem esses dados, não é possível preparar a encomenda de forma determinada nem verificar a devolução do stock.
- Consultar os detalhes de uma encomenda: O passo «consulto os detalhes de uma encomenda associada à conta» não identifica a encomenda. Sem dados concretos para a preparar, não é possível garantir que exista uma encomenda a consultar.
- Repetir uma encomenda incluindo apenas produtos com stock: O passo «tenho uma encomenda associada à conta que inclui produtos com e sem stock» não identifica a encomenda nem os produtos. Não é possível preparar dados de teste determinísticos para verificar a repetição com apenas os produtos disponíveis.
- Impedir o cancelamento de uma encomenda não elegível: O passo «tenho uma encomenda associada à conta num estado diferente de "Pendente" e "Paga"» não identifica uma encomenda concreta nem fixa um estado específico. Assim, não é possível preparar com garantia os dados necessários para o teste.
- Apresentar opção para tentar novamente quando um serviço falha: O passo «um serviço falha» depende de uma falha de serviço que os passos não provocam nem configuram; não é possível garantir essa condição através das ações descritas no browser.
- Ordenar por relevância por omissão: elemento não localizado: Then os produtos "em destaque" são apresentados primeiro na lista do catálogo
- Ordenar os produtos do catálogo: elemento não localizado: Then os produtos apresentados na página "Catálogo" seguem a ordenação escolhida
- Remover um filtro individualmente: elemento não localizado: And removo individualmente o filtro de preço
- Recusar um intervalo de preço inválido: elemento não localizado: Then o filtro de preço não é aplicado ao catálogo
- Filtrar produtos por preço: elemento não localizado: Then os produtos apresentados têm um preço entre "100" e "1000"
- Navegar para uma categoria: elemento não localizado: And seleciono "Computadores" na "navegação por categorias"
- Escolher a vista do catálogo: elemento não localizado: Then o catálogo apresenta os produtos na vista "lista"
- Limitar a quantidade no carrinho a 10: elemento não localizado: And atualiza a quantidade de "Monitor UltraVisão 27″" para "11"
- Limitar a quantidade no carrinho ao stock disponível: elemento não localizado: And atualiza a quantidade de "Monitor UltraVisão 27″" para "3"
- Adicionar um produto disponível ao carrinho com a quantidade selecionada: elemento não localizado: Then o produto "Portátil Aurora Book 14" é apresentado no carrinho com a quantidade "2"
- Impedir a adição de um produto esgotado: elemento não localizado: Then o produto "Monitor UltraVisão 27″" não é apresentado no carrinho
- Anular e repor uma linha do carrinho no mesmo lugar: elemento não localizado: And remove a linha do produto "Monitor UltraVisão 27″"
- Impedir a utilização de dois códigos promocionais na mesma encomenda: elemento não localizado: And aplico o código "AURORA10"
- Aplicar o código BEMVINDO5 ao atingir o valor mínimo: elemento não localizado: When aplico o código "BEMVINDO5"
- Aplicar o código AURORA10 ao atingir o valor mínimo: elemento não localizado: When aplico o código "AURORA10"
- Oferecer envio normal gratuito a partir de 50 €: elemento não localizado: Given estou no checkout com o total da compra após descontos de "50 €" e um código postal que não começa por "9"
- Apresentar o custo e o prazo do envio expresso disponível: elemento não localizado: Given estou no checkout e o método de envio "expresso" está disponível
- Aplicar o custo do envio normal abaixo do limite de portes grátis: elemento não localizado: Given estou no checkout com o total da compra após descontos de "49,99 €"
- Aplicar a sobretaxa e indisponibilizar o envio expresso para códigos postais começados por 9: elemento não localizado: Given estou no checkout com o total da compra após descontos de "50 €" e um código postal que começa por "9"
- Apresentar o levantamento gratuito e o prazo nas lojas disponíveis: elemento não localizado: Given estou no checkout
- Validar o número de telemóvel para MB WAY: elemento não localizado: And escolhi pagar por "MB WAY"
- Validar os dados do cartão: elemento não localizado: And escolhi pagar por "cartão"
- Percorrer as etapas do checkout como cliente: elemento não localizado: When percorro as etapas de entrega, envio, pagamento e revisão
- Confirmar uma encomenda com pagamento por Multibanco: elemento não localizado: When a encomenda é criada
- Percorrer as etapas do checkout como convidado: elemento não localizado: When percorro as etapas de entrega, envio, pagamento e revisão
- Impedir a confirmação sem aceitar os Termos e Condições: elemento não localizado: And estou na revisão da encomenda sem aceitar os "Termos e Condições"
- Apresentar a validade da referência Multibanco: elemento não localizado: When é gerada a referência de pagamento
- Regressar à área de cliente pretendida após iniciar sessão: elemento não localizado: When introduzo o email da conta cliente no campo "email"
- Encaminhar o gestor para o backoffice sem destino definido: elemento não localizado: And introduzo o email da conta de gestor no campo "email"
- Iniciar sessão com uma conta de cliente válida: elemento não localizado: When introduzo o email válido da conta de cliente no campo "email"
- Permitir ao gestor gerir encomendas, produtos e utilizadores no backoffice: elemento não localizado: And introduzo o email da conta de gestor no campo "email"
- Recusar o acesso do cliente ao backoffice: elemento não localizado: When tento aceder ao "backoffice"
- Bloquear o email após cinco falhas consecutivas: elemento não localizado: When introduzo o email da conta no campo "email"
- Criar uma conta com os campos obrigatórios válidos e sem telemóvel nem NIF: elemento não localizado: And aceitei os Termos e Condições
- Impedir o registo quando falta um campo obrigatório ou a aceitação dos termos: elemento não localizado: When tento submeter o registo sem preencher "nome" ou sem aceitar os Termos e Condições
- Impedir o registo quando o telemóvel indicado não é válido: elemento não localizado: When tento submeter o registo
- Impedir o registo quando a palavra-passe tem menos de 8 caracteres: elemento não localizado: When a palavra-passe tem menos de 8 caracteres
- Impedir o registo quando o nome tem menos de 3 caracteres: elemento não localizado: When o nome tem menos de 3 caracteres
- Impedir o registo quando a palavra-passe não coincide com a confirmação: elemento não localizado: When a palavra-passe e a respetiva confirmação não coincidem
- Impedir o registo quando o NIF indicado não é válido: elemento não localizado: Given que indiquei um NIF com o valor "123"
- Impedir o registo quando a palavra-passe não cumpre os requisitos de composição: elemento não localizado: When a palavra-passe não inclui pelo menos uma maiúscula
- É apresentada a mesma mensagem para endereços com e sem conta associada: elemento não localizado: When acedo à opção "recuperação da palavra-passe"
- A palavra-passe é atualizada quando cumpre todos os requisitos: elemento não localizado: And estou a editar o perfil
- O email do perfil não pode ser alterado: elemento não localizado: And estou a editar o perfil
- A alteração da palavra-passe não é aceite quando os requisitos não são cumpridos: elemento não localizado: And estou a editar o perfil
- Consultar as encomendas associadas à conta: elemento não localizado: When acedo à "área de encomendas"
- Filtrar as encomendas associadas à conta: elemento não localizado: When acedo à "área de encomendas"
- Recusar uma morada com nome duplicado: elemento não localizado: When tento guardar uma morada com o nome "Casa"
- Usar a morada predefinida no checkout: elemento não localizado: When inicio o checkout
- Definir a primeira morada restante como predefinida: elemento não localizado: And defino a morada com o nome "Casa" como predefinida
- Impedir guardar uma sexta morada: elemento não localizado: And guardo uma morada com o nome "Casa"
- Um comentário com menos de 10 caracteres não permite uma segunda avaliação: elemento não localizado: And preencho o campo "classificação" com "5"
- Uma avaliação com comentário entre 10 e 1000 caracteres é aceite: elemento não localizado: And preencho o campo "classificação" com "5"
- Uma avaliação sem título não é aceite: elemento não localizado: And preencho o campo "classificação" com "5"
- Uma classificação inferior a 1 ou superior a 5 não é aceite: elemento não localizado: And preencho o campo "classificação" com "0"
- Uma avaliação válida é aceite sem comentário: elemento não localizado: And preencho o campo "classificação" com "5"
- Um visitante não pode submeter uma avaliação: elemento não localizado: Then é apresentada a página "Iniciar sessão" e não posso submeter uma avaliação
- Um comentário com mais de 1000 caracteres não permite uma segunda avaliação: elemento não localizado: And preencho o campo "classificação" com "5"
- Uma avaliação sem classificação não é aceite: elemento não localizado: And preencho o campo "título" com "Avaliação sem classificação"
- Um cliente não pode avaliar novamente um produto já avaliado: elemento não localizado: And preencho o campo "classificação" com "5"
- Configurar a latência simulada: elemento não localizado: And defino a latência para "500" nas "definições de latência e simulação de falhas"
- Repor dados locais da loja: elemento não localizado: Then o produto "Monitor UltraVisão 27″" é apresentado no carrinho
- Fechar uma notificação de sucesso ou erro: elemento não localizado: And é apresentada uma notificação de sucesso ou erro
- Solicitar confirmação antes de remover um produto do carrinho: elemento não localizado: And remove a linha do produto "Monitor UltraVisão 27″"
- Aguardar que uma notificação de sucesso ou erro desapareça: elemento não localizado: Then a notificação de "sucesso ou erro" deixa de ser apresentada
- Apresentar datas e valores nos formatos definidos: elemento não localizado: When a loja apresenta a data e o valor
- Limpar todos os filtros aplicados: passo que não se consegue gerar: 'são apresentados os produtos do "Catálogo", sem a categoria "Computadores", os preços "100" e "1000" ou o estado "em stock"': o valor 'Catálogo' não aparece no passo

## Como correr

```bash
pip install -r requirements.txt
playwright install
APP_URL=https://lnl10.github.io/xtwins-github-sandbox/ pytest
```

`APP_URL` é o endereço da aplicação a testar; o código lê-o sempre do ambiente.

## Segredos

Estas variáveis de ambiente têm de estar definidas ao correr; os valores nunca ficam no pacote
(`.env.example` lista-as). O login é feito uma vez por sessão de testes, no `conftest.py`, com o utilizador
de teste destas variáveis; os cenários autenticados começam já com sessão.

- `APP_URL`
- `APP_USERNAME`
- `APP_PASSWORD`

A página de login é aberta relativamente à pasta de `APP_URL`, por isso uma aplicação servida sob um
prefixo (`https://servidor/prefixo/`) faz o login no sítio certo; termine `APP_URL` em `/` quando for uma
pasta. Limitação conhecida: as páginas dos cenários são abertas pelo caminho absoluto no servidor, como
na geração, por isso o prefixo do caminho tem de ser o mesmo na geração e na execução.

## Resultados no Xray

Cada cenário dos casos de teste publicados no Xray tem a tag com a chave do teste (`@<chave>`). Corra os testes
gerando o `cucumber.json` e importe-o para o Xray:

```bash
pytest --cucumberjson=cucumber.json
python scripts/import_xray_results.py
```

O script cria uma execução no Xray com os resultados e mostra a sua chave. Só usa a biblioteca padrão do Python;
o caminho do ficheiro pode ser dado como argumento (por omissão `cucumber.json`). Defina estas variáveis de
ambiente (uma API key do Xray Cloud; os valores nunca ficam no pacote):

- `XRAY_CLIENT_ID`
- `XRAY_CLIENT_SECRET`
