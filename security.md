# Política de Segurança — Professor Aquiles

## Versões suportadas

| Versão | Status |
| --- | --- |
| 1.x (atual) | Suportada |

## Reportando vulnerabilidades

**Não abra uma issue pública** para vulnerabilidades. Use os *Security Advisories* privados do repositório ou contate o mantenedor diretamente.

Inclua no relato:

- Descrição do problema e do impacto esperado;
- Versão/commit afetado e sistema operacional;
- Passos de reprodução ou PoC mínimo;
- Sugestão de correção, se houver.

**Não anexe credenciais reais** aos relatos: substitua por valores fictícios.

Prazos alvo: confirmação de recebimento em até 5 dias úteis, análise em até 15 dias e correção coordenada conforme a gravidade.

## Escopo de segurança

O Professor Aquiles é uma ferramenta CLI de análise estática, executada localmente. Ele:

- lê arquivos de texto do caminho informado via `--path`;
- não faz requisições de rede nem envia dados para serviços externos;
- não executa o conteúdo dos arquivos escaneados;
- não modifica os arquivos analisados.

## Boas práticas de uso

- Execute a varredura apenas em diretórios de sua confiança: todos os arquivos de texto dentro do caminho são lidos.
- Trate a saída do scanner como **informação sensível**: a análise de entropia exibe os primeiros caracteres de strings suspeitas.
- Nunca cole logs de varredura em canais públicos sem revisar o conteúdo.
- Mantenha `.env` fora do controle de versão e use `.env.example` somente com valores fictícios.
- Se uma chave for encontrada, **rotacione-a**; removê-la do arquivo não apaga o histórico do Git.

## Limitações conhecidas

- Os padrões regex cobrem somente os provedores listados em `aquiles/checks/pattern_scan.py`; chaves de outros serviços dependem da análise de entropia.
- O limite de entropia de Shannon (4.5) gera falsos positivos (hashes, Base64, arquivos minificados) e pode deixar passar chaves de baixa entropia.
- A comparação `.env`/`.env.example` verifica apenas **nomes** de variáveis, não valores.
- A checagem do `.gitignore` reconhece apenas os padrões explícitos `.env`, `.env*`, `*.env`, `/.env` e `**/.env`; regras personalizadas podem não ser detectadas.
- Os diretórios `.git`, `.venv` e `__pycache__` são ignorados, bem como arquivos não-UTF-8 ou sem permissão de leitura.
- A ferramenta é uma camada auxiliar e não substitui revisão humana, rotação de credenciais ou scanners dedicados.

## Divulgação

Após a correção, publicaremos um aviso com crédito ao reportante, caso deseje.
