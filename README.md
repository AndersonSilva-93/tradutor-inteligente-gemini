# Tradudor Inteligente com Gemini AI
Este é um aplicativo de chatbot desenvolvido em Python que utiliza a API do Google Gemini (modelo 2.5-flash) para realizar traduções automáticas bidirecionais entre Português (PT-BR) e Inglês (EN).  

## Tecnologias Utilizadas
* **Linguagem:** Python 3.13+
* **IA:** Google Gemini API

## Estrutura do Projeto

```text
PROJETO_TRADUTOR/
├── .env                # Chaves secretas (não versionado)
├── .gitignore          # Proteção contra vazamento de segredos
├── app.py              # Script principal do tradutor
├── requirements.txt    # Lista de dependências do projeto
├── venv/               # Ambiente virtual Python
└── scripts/
    └── teste_modelos.py # Ferramenta de diagnóstico de modelos

## Como Configurar

1. **Pré-requisitos:** Possuir o Python instalado em sua máquina.
2. **API Key:** Obter uma chave gratuita no [Google AI Studio](https://aistudio.google.com/)[cite: 1].
3. **Dependências:** No terminal, instale as bibliotecas necessárias:
   ```bash
   pip install -r requirements.txt
   ```
4. **Segurança:** Crie um arquivo `.env` na raiz do projeto e insira sua chave:
   ```env
   GEMINI_API_KEY=SUA_CHAVE_AQUI
   ```