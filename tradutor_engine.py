import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

# 1. Configurando Ambiente e Segurança
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Inicialização do Cliente
client = genai.Client(api_key=api_key)
MODELO = "gemini-2.5-flash" #lembrar de atualizar a versão do modelo.

instrucao = "Traduza de PT-BR para EN ou EN para PT-BR. Responda APENAS com a tradução."

def traduzir_texto(texto):
    """Encapsula a lógica de tradução para ser usada no terminal ou na GUI"""
    try:
        resposta = client.models.generate_content(
            model=MODELO,
            contents=texto,
            config=types.GenerateContentConfig(system_instruction=instrucao)
        )
        return resposta.text
    except Exception as e:
        if "429" in str(e) or "quota" in str(e).lower():
            return "LIMITE_ATINGIDO"
        return f"Erro: {e}"

# --- Interface de Terminal (Executada apenas se este arquivo for rodado diretamente) ---
if __name__ == "__main__":
    print("--- TRADUTOR RESILIENTE ATIVADO ---")
    
    while True:
        entrada = input("\nDigite o texto (ou 'sair'): ")
        
        if entrada.lower() == 'sair':
            break

        if not entrada.strip():
            continue

        resultado = traduzir_texto(entrada)

        if resultado == "LIMITE_ATINGIDO":
            print("Limite atingido. Aguardando 35 segundos...")
            time.sleep(35)
        else:
            print(f"Resultado: {resultado}")
            # Uma pausa de 35 segundos é suficiente para a cota gratuita atual
            time.sleep(35)