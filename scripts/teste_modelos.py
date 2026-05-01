import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("--- MODELOS DISPONÍVEIS NA SUA CHAVE ---")
# Usando a estrutura correta da biblioteca nova
for m in client.models.list():
    print(f"Modelo: {m.name}")