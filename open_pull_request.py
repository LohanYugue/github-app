import os
import time
from github import Github, Auth

# --- CONFIGURAÇÕES ---
# Para facilitar, você pode definir as variáveis em .env e exportá-las no shell antes de rodar.
APP_ID = int(os.getenv("GITHUB_APP_ID"))
INSTALLATION_ID = int(os.getenv("GITHUB_INSTALLATION_ID"))
REPO_NAME = os.getenv("GITHUB_REPO_NAME")

# Validações necessárias para evitar execuções com dados ausentes
if not APP_ID:
    raise ValueError("GITHUB_APP_ID não definido. Defina na variável de ambiente ou em .env")
if not INSTALLATION_ID:
    raise ValueError("GITHUB_INSTALLATION_ID não definido. Defina na variável de ambiente ou em .env")
if not REPO_NAME:
    raise ValueError("GITHUB_REPO_NAME não definido. Defina na variável de ambiente ou em .env")

# Configuração de Branches
HEAD_BRANCH = os.getenv("GITHUB_HEAD_BRANCH")
BASE_BRANCH = os.getenv("GITHUB_BASE_BRANCH")

# Detalhes do PR
TITLE = "🤖 PR Automático do GitHub App"
BODY = "Este PR foi criado automaticamente usando a autenticação de GitHub App."

def run_github_app_flow():
    # 1. Carregar a chave
    with open("key.pem", "r") as f:
        private_key = f.read().strip()
    
    # 2. Autenticação
    auth = Auth.AppAuth(APP_ID, private_key)
    installation_auth = auth.get_installation_auth(INSTALLATION_ID)
    g = Github(auth=installation_auth)
    
    repo = g.get_repo(REPO_NAME)
    
    # --- STEP 1: LISTAR PRs ---
    # Se falhar aqui, o Traceback será exibido sem filtros
    print(f"--- 🔍 Listando Pull Requests em: {REPO_NAME} ---")
    pulls = repo.get_pulls(state='open')
    print(f"Total de PRs abertos: {pulls.totalCount}")
    
    for pr in pulls[:3]:
        print(f"Found PR: #{pr.number} - {pr.title}")

    # --- STEP 2: CRIAR O PR ---
    # Se falhar (ex: 422 ou 403), o erro completo interromperá o script
    print(f"\n🚀 Tentando criar PR: {HEAD_BRANCH} -> {BASE_BRANCH}...")
    
    new_pr = repo.create_pull(
        title=TITLE,
        body=BODY,
        head=HEAD_BRANCH,
        base=BASE_BRANCH
    )
    
    print(f"✅ SUCESSO! Novo PR criado: {new_pr.html_url}")
    return new_pr

if __name__ == "__main__":
    run_github_app_flow()
