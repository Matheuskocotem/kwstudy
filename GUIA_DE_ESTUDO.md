# Guia de Estudo — Exercícios Progressivos

Faça na ordem. Cada exercício constrói sobre o anterior. A solução de cada
um já está implementável com o que existe no projeto.

---

## Nível 1 — Entender o que já existe

### Exercício 1.1
Rode `python run.py default_scenario --headed` e assista os 3 testes rodando.
Observe os logs no terminal: cada `→ KeywordName` mostra o que está executando.

### Exercício 1.2
Abra `test_cases/sauce_1_case.json`. Identifique, para cada valor:
é Test Constant, Dataset, Input/Output ou Dado Especial?
(Dica: olhe quais usam `$JIRA{}` e quais são literais.)

### Exercício 1.3
Abra `keywords/login_keywords.py`. Encontre o `@keyword("Login")`.
Entenda como o nome no JSON ("Login") chega nesse método.

---

## Nível 2 — Mexer nos dados

### Exercício 2.1
No `config/jira_dataset.json`, troque o `product` de SAUCE-1 para
`"Sauce Labs Bike Light"`. Rode de novo. Repare que o TESTE não mudou,
só o dado. Esse é o ponto central do Dataset.

### Exercício 2.2
Crie um novo usuário no dataset: rode SAUCE-1 com `problem_user` em vez de
`standard_user` (esse usuário existe no SauceDemo e tem bugs de propósito).
Observe se algum passo quebra.

### Exercício 2.3
Adicione um campo `"first_name": "$JIRA{first_name}"` no dataset de SAUCE-1
e use ele no `FillCheckoutInfo` em vez do "John" fixo. Cadastre o valor no
jira_dataset.json.

---

## Nível 3 — Criar keywords novas

### Exercício 3.1
Crie a keyword `RemoveProductFromCart` em `inventory_keywords.py`.
No SauceDemo, o botão de remover tem id `remove-{product-id}`.
(Dica: copie a lógica do `AddProductToCart`.)

### Exercício 3.2
Crie a keyword `Logout` em `common_keywords.py`.
No SauceDemo: clicar no menu (id `react-burger-menu-btn`), depois no
link de logout (id `logout_sidebar_link`).

### Exercício 3.3
Crie a keyword `AssertProductPrice` que valida o preço de um produto.
Param: `{ "product": "...", "price": "$29.99" }`.

---

## Nível 4 — Criar testes novos

### Exercício 4.1
Crie `sauce_4_case.json`: login, adicionar 3 produtos, ir ao carrinho,
remover 1 (usa a keyword do 3.1), validar badge = 2.

### Exercício 4.2
Crie um scenario `regression_full.json` que roda SAUCE-1 até SAUCE-4.

### Exercício 4.3
Teste negativo: crie um teste que tenta login com senha errada e valida
a mensagem de erro (use `AssertLoginError`).

---

## Nível 5 — Entender o E2E (memória)

### Exercício 5.1
O SAUCE-1 grava `order_confirmation` na memória (keyword
`GetOrderConfirmation`). Crie um SAUCE-5 que roda DEPOIS no mesmo scenario
e usa `"#order_confirmation"` num `AssertTextVisible`. Veja o Output de um
teste virar Input do outro.

### Exercício 5.2
Leia `engine/parameter_resolver.py`. Explique com suas palavras a diferença
entre como `$JIRA{x}` e `#x` são resolvidos.

---

## Desafio final

Implemente um relatório simples: ao final do scenario, imprima quantos
testes passaram e quantos falharam, com o tempo de cada um.
(Dica: mexa no `orchestrator.py`, capture exceções por teste.)
