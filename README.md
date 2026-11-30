# 🛡️ Professor Aquiles: Scanner de Segredos

Uma ferramenta CLI (Command Line Interface) em Python para ajudar desenvolvedores a evitarem o vazamento de chaves de API e dados sensíveis em repositórios Git.

## Funcionalidades
1. **Checagem de .gitignore:** Verifica se o arquivo `.env` está sendo ignorado.
2. **Comparação de Variáveis:** Compara o `.env` real com o `.env.example` para avisar sobre chaves faltando ou sobrando.
3. **Varredura de Padrões (Regex):** Escaneia os arquivos do projeto em busca de chaves de API vazadas (Google, OpenAI, Anthropic, AWS, Stripe, etc).
4. **Detecção por Entropia (Shannon):** Utiliza a Teoria da Informação para encontrar chaves desconhecidas e tokens aleatórios baseando-se no caos matemático do texto.

## Como rodar
1. Clone o repositório.
2. Crie e ative o ambiente virtual (`python3 -m venv .venv` e `source .venv/bin/activate`).
3. Rode o comando:
   `python3 main.py`

## Uso Avançado
Você pode escanear uma pasta específica passando o parâmetro `--path`:
`python3 main.py --path /caminho/da/pasta`
