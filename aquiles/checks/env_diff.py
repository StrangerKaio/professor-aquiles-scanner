import os
from typing import List, Tuple, Union

def compara_envs(caminho_do_projeto=".") -> Tuple[Union[List[str], str], List[str]]:
    caminho_env = os.path.join(caminho_do_projeto, ".env")
    caminho_example = os.path.join(caminho_do_projeto, ".env.example")

    if not os.path.exists(caminho_env) or not os.path.exists(caminho_example):
        return "Aviso: .env ou .env.example não encontrado.", []

    with open(caminho_env, "r") as f_env, open(caminho_example, "r") as f_example:
        linhas_env = f_env.readlines()
        linhas_example = f_example.readlines()

    chaves_env = []
    chaves_example = []

    def extrair_chaves(linhas: List[str]) -> List[str]:
        chaves = []
        for linha in linhas:
            linha_limpa = linha.strip()
            if not linha_limpa or linha_limpa.startswith("#"):
                continue
            
            linha_limpa = linha_limpa.replace("export ", "")
            
            chave = linha_limpa.split("=")[0].strip()
            if chave: 
                chaves.append(chave)
        return chaves

    chaves_env = extrair_chaves(linhas_env)
    chaves_example = extrair_chaves(linhas_example)

    conjunto_env = set(chaves_env)
    conjunto_example = set(chaves_example)

    faltando = list(conjunto_example - conjunto_env)
    sobrando = list(conjunto_env - conjunto_example)
    
    return sorted(faltando), sorted(sobrando)
