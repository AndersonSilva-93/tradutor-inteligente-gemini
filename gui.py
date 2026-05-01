import threading
import customtkinter as ctk # A biblioteca da interface
from tradutor_engine import traduzir_texto 

# --- FUNÇÕES DE LÓGICA ---

def tarefa_de_traducao():
    # Pega o texto da caixa de entrada que criaremos abaixo
    texto = caixa_entrada.get()
    
    if not texto.strip():
        return

    def processo():
        try:
            resultado = traduzir_texto(texto)
            # Limpa e insere o resultado na interface
            caixa_saida.delete(0, "end")
            caixa_saida.insert(0, resultado)
        except Exception as e:
            caixa_saida.insert(0, f"Erro: {e}")

    threading.Thread(target=processo, daemon=True).start()

# --- MONTAGEM DA INTERFACE (GUI) ---

janela = ctk.CTk() # Cria a janela principal
janela.title("Tradutor IA - Anderson")
janela.geometry("400x300")

# 1. Campo de Entrada
caixa_entrada = ctk.CTkEntry(janela, placeholder_text="Digite aqui...")
caixa_entrada.pack(pady=20, padx=20, fill="x")

# 2. Botão que dispara a Thread
botao = ctk.CTkButton(janela, text="Traduzir", command=tarefa_de_traducao)
botao.pack(pady=10)

# 3. Campo de Saída (Resultado)
caixa_saida = ctk.CTkEntry(janela)
caixa_saida.pack(pady=20, padx=20, fill="x")

janela.mainloop() # Mantém a janela aberta