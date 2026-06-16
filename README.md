# Keyword-Driven Testing — Projeto de Estudo

Um projeto de automação keyword-driven completo e enxuto, criado para
aprender a arquitetura usada no projeto de QA da empresa. Site-alvo:
**SauceDemo** (https://www.saucedemo.com) — site oficial de prática de QA.

---

## O que é "Keyword-Driven"?

Em vez de escrever cada teste em código Python, a gente:

1. Cria **keywords** reutilizáveis (ex: `Login`, `AddProductToCart`).
2. Escreve os **testes em JSON**, só chamando keywords e passando dados.
3. Um **motor (engine)** lê o JSON e executa as keywords na ordem.

Vantagem: quem escreve testes não precisa programar — só monta JSON. E as
keywords são reaproveitadas entre dezenas de testes.

---

## Estrutura do projeto

    kwstudy/
    ├── run.py                      # ponto de entrada — roda um scenario
    ├── requirements.txt
    │
    ├── keywords/                   # as keywords reutilizáveis
    │   ├── registry.py             # o decorator @keyword
    │   ├── base_keywords.py        # helpers (clicar, digitar, esperar)
    │   ├── common_keywords.py      # OpenSite, asserts genéricos
    │   ├── login_keywords.py       # Login, AssertLoginError
    │   ├── inventory_keywords.py   # AddProductToCart, SortProducts...
    │   ├── cart_keywords.py        # Checkout, AssertProductInCart...
    │   └── checkout_keywords.py    # FillCheckoutInfo, FinishCheckout...
    │
    ├── context/                    # estado compartilhado + grupos de keyword
    │   ├── base_context.py         # memória (Input/Output)
    │   └── saucedemo_context.py    # driver + propriedades das keywords
    │
    ├── engine/                     # o motor
    │   ├── models.py               # valida o JSON do test case / scenario
    │   ├── parameter_resolver.py   # resolve $JIRA{} e #tokens
    │   ├── keyword_executor.py     # descobre e roda keywords por nome
    │   └── orchestrator.py         # roda um scenario inteiro
    │
    ├── test_cases/                 # os testes em JSON
    │   ├── sauce_1_case.json       # login + carrinho + checkout (com dataset)
    │   ├── sauce_2_case.json       # usuário bloqueado (teste negativo)
    │   └── sauce_3_case.json       # ordenação + múltiplos produtos
    │
    ├── scenarios/                  # agrupam test cases num plano
    │   ├── default_scenario.json   # roda os 3 testes
    │   ├── checkout_flow.json
    │   └── login_flow.json
    │
    └── config/
        └── jira_dataset.json       # SIMULA o Dataset do Jira (chave-valor)

---

## Pré-requisitos

- **Python 3.10+** instalado. Teste com: `python --version`
  (se `python` não funcionar, tente `py --version` no Windows)
- **Google Chrome** instalado (qualquer versão recente).
- O `webdriver-manager` baixa o ChromeDriver certo sozinho na 1a execução —
  você NÃO precisa baixar driver manualmente.

---

## Setup (passo a passo)

### Windows (PowerShell)

    # 1. Entrar na pasta do projeto
    cd C:\caminho\para\keyword_driven_study

    # 2. Criar o ambiente virtual (só na primeira vez)
    python -m venv venv

    # 3. Ativar o ambiente virtual
    venv\Scripts\Activate.ps1

    # --- Se der erro de "execução de scripts desabilitada", rode UMA vez: ---
    #     Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
    #     e depois repita o passo 3.

    # 4. Instalar as dependências (só na primeira vez)
    pip install -r requirements.txt

Quando o venv estiver ativo, vai aparecer `(venv)` no início da linha.

### Windows (CMD — Prompt de Comando)

    cd C:\caminho\para\keyword_driven_study
    python -m venv venv
    venv\Scripts\activate.bat
    pip install -r requirements.txt

### Linux / Mac

    cd caminho/para/keyword_driven_study
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

---

## Como rodar

Com o venv ATIVO (aparece `(venv)` na linha), rode:

    # Scenario padrão — os 3 testes, SEM abrir janela do browser (mais rápido)
    python run.py

    # Vendo o browser abrir (recomendado pra estudar / depurar)
    python run.py default_scenario --headed

    # Rodar só um scenario específico
    python run.py checkout_flow --headed
    python run.py login_flow --headed

No Windows, se `python` não funcionar, troque por `py`:

    py run.py default_scenario --headed

---

## Toda vez que voltar a usar o projeto

Você só cria o venv e instala uma vez. Depois, basta ATIVAR e rodar:

    # Windows PowerShell
    venv\Scripts\Activate.ps1
    python run.py default_scenario --headed

    # Linux / Mac
    source venv/bin/activate
    python run.py default_scenario --headed

Para sair do ambiente virtual, digite `deactivate`.

---

## Problemas comuns

| Erro                                              | Solução                                                       |
|---------------------------------------------------|---------------------------------------------------------------|
| `source : O termo 'source' não é reconhecido`     | Você está no Windows. Use `venv\Scripts\Activate.ps1`         |
| `execução de scripts foi desabilitada`            | Rode `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`    |
| `python não é reconhecido`                        | Tente `py` no lugar de `python`, ou reinstale o Python marcando "Add to PATH" |
| `ModuleNotFoundError: No module named 'selenium'` | O venv não está ativo OU faltou `pip install -r requirements.txt` |
| Chrome não abre / erro de driver                  | Confirme que o Chrome está instalado; apague a pasta `.wdm` em `C:\Users\seu_user\` e rode de novo |
| `SessionNotCreatedException ... version`          | Atualize o Chrome pela última versão e rode de novo           |

---

## Como o fluxo funciona (passo a passo)

1. `run.py` carrega o scenario (ex: lista [SAUCE-1, SAUCE-2, SAUCE-3]).
2. O `Orchestrator` abre cada test case JSON.
3. Para cada teste, resolve o bloco `dataset`:
   - vê `"username": "$JIRA{username}"`
   - busca `username` no `config/jira_dataset.json` (simula o Jira)
   - guarda o valor real (`standard_user`)
4. O `KeywordExecutor` descobre todas as keywords (via @keyword).
5. Roda cada step: para cada keyword, resolve os tokens do param e executa.
6. A memória é compartilhada entre os testes do scenario (Output -> Input).

---

## As 3 formas de passar dado (a "nova arquitetura")

| Como aparece no JSON      | O que é         | De onde vem o valor          |
|---------------------------|-----------------|------------------------------|
| `"secret_sauce"`          | Test Constant   | o próprio teste (fixo)       |
| `"$JIRA{password}"`       | Dataset         | config/jira_dataset.json     |
| `"#order_confirmation"`   | Input/Output    | memória (outro teste gravou) |
| `"#today"`                | Dado Especial   | gerado na hora               |

Veja `GUIA_DE_ESTUDO.md` para os exercícios.
