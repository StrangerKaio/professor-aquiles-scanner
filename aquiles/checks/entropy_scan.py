import re
import math
from pathlib import Path
from collections import Counter
from typing import List, Dict

LIMIAR_ENTROPIA = 4.5

def calcular_entropia(texto: str) -> float:
    """Calcula a Entropia de Shannon de uma string."""
    if not texto:
        return 0.0
    
    tamanho = len(texto)
    contagem = Counter(texto)
    
    entropia = 0.0
    for char, qtd in contagem.items():
        probabilidade = qtd / tamanho
        entropia -= probabilidade * math.log2(probabilidade)
        
    return entropia

def varrer_entropia(caminho_do_projeto=".") -> List[Dict]:
    achados = []
    raiz = Path(caminho_do_projeto)
    
    regex_string = re.compile(r"[a-zA-Z0-9_\-+=/]{20,100}")

    for item in raiz.rglob('*'):
        if any(ignorar in item.parts for ignorar in ['.git', '.venv', '__pycache__']):
            continue
            
        if item.is_file():
            try:
                conteudo = item.read_text(encoding="utf-8")
                linhas = conteudo.splitlines()
                
                for numero_linha, texto_linha in enumerate(linhas, start=1):
                    
                    matches = regex_string.findall(texto_linha)
                    
                    for palavra in matches:
                        nota = calcular_entropia(palavra)
                        if nota >= LIMIAR_ENTROPIA:
                            achados.append({
                                "arquivo": str(item),
                                "linha": numero_linha,
                                "nota": round(nota, 2),
                                "trecho": palavra[:10] + "..." 
                            })
            except (UnicodeDecodeError, PermissionError):
                pass
                
    return achados
