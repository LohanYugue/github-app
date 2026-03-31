import os
import jwt
import time
import requests
from github import Github, Auth

APP_ID = int(os.getenv("GITHUB_APP_ID"))
KEY_PATH = "key.pem"

def test_github_auth():
    print("--- 🔍 Iniciando Diagnóstico de Autenticação ---")
    
    # 1. Teste de Leitura da Chave
    try:
        with open(KEY_PATH, "r") as f:
            private_key = f.read().strip()
        print("✅ Arquivo key.pem lido com sucesso.")
    except Exception as e:
        print(f"❌ Erro ao ler key.pem: {e}")
        return

    # 2. Teste de Geração Manual de JWT (O que o PyGithub faz internamente)
    try:
        payload = {
            "iat": int(time.time()) - 120,
            "exp": int(time.time()) + (10 * 60),
            "iss": APP_ID,
        }
        # Se falhar aqui, a chave está mal formatada para a biblioteca cryptography
        encoded_jwt = jwt.encode(payload, private_key, algorithm="RS256")
        print("✅ JWT gerado e assinado com sucesso localmente.")
    except Exception as e:
        print(f"❌ Erro ao assinar o JWT: {e}")
        print("💡 Dica: Verifique se a chave começa com '-----BEGIN RSA PRIVATE KEY-----'")
        return

    # 3. Teste de Conexão com o GitHub usando o JWT
    print("🛰️ Testando comunicação com GitHub API...")
    headers = {
        "Authorization": f"Bearer {encoded_jwt}",
        "Accept": "application/vnd.github+json",
    }
    
    response = requests.get("https://api.github.com/app", headers=headers)
    
    if response.status_code == 200:
        app_info = response.json()
        print(f"✅ Autenticação com o GitHub FUNCIONOU!")
        print(f"   Nome do App: {app_info.get('name')}")
        print(f"   ID verificado: {app_info.get('id')}")
    else:
        print(f"❌ O GitHub rejeitou o Token (Erro {response.status_code})")
        print(f"   Mensagem: {response.text}")

if __name__ == "__main__":
    test_github_auth()
