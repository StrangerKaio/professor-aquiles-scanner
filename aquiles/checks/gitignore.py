import os

def verificar_gitignore(caminho_do_projeto=".") -> Union[bool, str]:
    caminho_gitignore = os.path.join(caminho_do_projeto, ".gitignore")

    if not os.path.exists(caminho_gitignore):
        return "Aviso: Arquivo .gitignore não encontrado."

    with open(caminho_gitignore, "r") as arquivo:
        linhas = arquivo.readlines()

    for linha in linhas:
        linha_limpa = linha.strip()
        if not linha_limpa or linha_limpa.startswith("#"):
            continue
        
        regras_validas = [".env", ".env*", "*.env", "**/.env", "/.env"]
        if linha_limpa in regras_validas:
            return True

    return False
