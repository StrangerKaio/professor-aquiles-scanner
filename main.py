import os
import sys
import argparse
from aquiles.checks.gitignore import verificar_gitignore
from aquiles.checks.env_diff import compara_envs
from aquiles.checks.pattern_scan import varrer_padroes

VERDE, VERMELHO, AMARELO, RESET = "\033[92m", "\033[91m", "\033[93m", "\033[0m"

def main():
    parser = argparse.ArgumentParser(description="Professor Aquiles: Scanner de Segredos")
    parser.add_argument("-p", "--path", default=".", help="Caminho do projeto a ser escaneado (padrão: pasta atual)")
    args = parser.parse_args()
    
    caminho = args.path
    erros_encontrados = False 

    print(f"{AMARELO}=== PROFESSOR AQUILES: SCANNER DE SEGREDOS ==={RESET}")
    print(f"Escaneando: {os.path.abspath(caminho)}\n")

    print("1. Verificando arquivo .gitignore...")
    resultado_git = verificar_gitignore(caminho)
    if resultado_git is True:
        print(f"   {VERDE}[OK] O arquivo .env está protegido pelo .gitignore.{RESET}")
    elif resultado_git is False:
        print(f"   {VERMELHO}[ALERTA] O arquivo .env NÃO está no .gitignore!{RESET}")
        erros_encontrados = True
    else:
        print(f"   {VERMELHO}[ERRO] {resultado_git}{RESET}")
        erros_encontrados = True

    print("\n2. Comparando .env com .env.example...")
    faltando, sobrando = compara_envs(caminho)
    if isinstance(faltando, str):
        print(f"   {VERMELHO}[ERRO] {faltando}{RESET}")
        erros_encontrados = True
    else:
        if not faltando and not sobrando:
            print(f"   {VERDE}[OK] O seu .env está sincronizado.{RESET}")
        else:
            if faltando:
                print(f"   {AMARELO}[AVISO] Faltam no .env: {', '.join(faltando)}{RESET}")
                erros_encontrados = True
            if sobrando:
                print(f"   {AMARELO}[AVISO] Sobrando no .env: {', '.join(sobrando)}{RESET}")


    print("\n3. Escaneando arquivos em busca de chaves vazadas...")
    vazamentos = varrer_padroes(caminho)
    if not vazamentos:
        print(f"   {VERDE}[OK] Nenhuma chave suspeita encontrada.{RESET}")
    else:
        print(f"   {VERMELHO}[PERIGO] {len(vazamentos)} possível(is) chave(s) vazada(s)!{RESET}")
        for v in vazamentos:
            print(f"      -> {v['tipo']} em {v['arquivo']} (linha {v['linha']})")
        erros_encontrados = True

    print(f"\n{AMARELO}=== FIM DA VARREDURA ==={RESET}")
    

    if erros_encontrados:
        sys.exit(1)

if __name__ == "__main__":
    main()
