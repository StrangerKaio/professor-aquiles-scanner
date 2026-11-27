import re
from pathlib import Path
from typing import List, Dict

PADROES = [
    {"nome": "Google API Key", "regex": r"AIza[0-9A-Za-z\-_]{35}"},
    {"nome": "Stripe Secret Key", "regex": r"sk_test_[0-9a-zA-Z]{24}"},
    {"nome": "AWS Access Key", "regex": r"AKIA[0-9A-Z]{16}"}, 
    {"nome": "Anthropic API Key", "regex": r"sk-ant-[a-zA-Z0-9\-_]{90,}"},
    {"nome": "OpenAI API Key (Proj)", "regex": r"sk-proj-[a-zA-Z0-9\-_]{40,}"},
    {"nome": "Hugging Face Token", "regex": r"hf_[a-zA-Z0-9]{34}"},
    {"nome": "GitHub Token", "regex": r"ghp_[a-zA-Z0-9]{36}"},
    {"nome": "Qwen API Key", "regex": r"sk-ws-[a-zA-Z0-9]{32}"}
]

def varrer_padroes(caminho_do_projeto=".") -> List[Dict]:
    achados = []
    
    raiz = Path(caminho_do_projeto)
    
    for item in raiz.rglob('*'):
        if any(ignorar in item.parts for ignorar in ['.git', '.venv', '__pycache__']):
            continue
            
        if item.is_file():
            try:
                conteudo = item.read_text(encoding="utf-8")
                linhas = conteudo.splitlines()
                
                for numero_linha, texto_linha in enumerate(linhas, start=1):
                    for padrao in PADROES:
                        if re.search(padrao["regex"], texto_linha):
                            achados.append({
                                "arquivo": str(item), 
                                "linha": numero_linha, 
                                "tipo": padrao["nome"]
                            })
            except (UnicodeDecodeError, PermissionError):
                pass
                
    return achados
