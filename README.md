# github-app

Este repositório contém scripts para testar e usar um GitHub App para criar pull requests automaticamente.

## Arquivos

- `generate_jwt.py`: verifica leitura de `key.pem`, gera JWT localmente e testa a autenticação com a API do GitHub.
- `open_pull_request.py`: autentica como GitHub App usando `APP_ID` + `INSTALLATION_ID`, lista PRs abertos e cria um PR de `HEAD_BRANCH` em `BASE_BRANCH`.
- `.env`: valores de configuração do app (não comitar com secrets reais em repositórios públicos).
- `key.pem` (não comitar): chave privada do GitHub App usada para assinar JWT.

## Requisitos

- Python 3.8+
- Instalar dependências:

```bash
pip install -r requirements.txt
```

## Configuração

1. Crie `key.pem` com a chave privada do seu GitHub App (fornecido pelo painel de aplicativos no GitHub).
2. Crie `.env` (ou copie o `.env` já existente) e preencha:

```env
GITHUB_APP_ID=<seu_app_id>
GITHUB_INSTALLATION_ID=<seu_installation_id>
GITHUB_REPO_NAME=<org/repo>
GITHUB_HEAD_BRANCH=<branch_local>
GITHUB_BASE_BRANCH=<branch_base>
```

3. Carregue variáveis de ambiente no shell:

```bash
export $(grep -v '^#' .env | xargs)
```

4. Opcional: use `python-dotenv` se preferir (não incluído no `requirements.txt`):

```bash
pip install python-dotenv
```

## Uso

```bash
python generate_jwt.py
```

```bash
python open_pull_request.py
```

- `generate_jwt.py`: faz diagnósticos de autenticação.
- `open_pull_request.py`: lista PRs abertos e cria um novo PR automaticamente.

> Nota: `key.pem` é obrigatório. Sem essa chave, a autenticação do GitHub App falhará.
