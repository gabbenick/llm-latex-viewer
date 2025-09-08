import streamlit as st
import requests
import json
import re

# --- Configurações ---
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder-v2:16b"

# --- Funções ---

def process_response_for_latex(response_text):
    """
    Processa a resposta do modelo para garantir a renderização correta do LaTeX.
    Esta é a versão final que lida com blocos de código externos e formatos LaTeX inconsistentes.
    """
    # Passo 1: Remover os delimitadores de bloco de código Markdown externos (` ``` `).
    # O modelo frequentemente envolve toda a sua resposta nisso.
    processed_text = response_text.strip()
    if processed_text.startswith('```') and processed_text.endswith('```'):
        # Remove a primeira e a última linha se elas contiverem os delimitadores
        lines = processed_text.split('\n')
        processed_text = '\n'.join(lines[1:-1])

    # Passo 2: Corrigir barras invertidas duplas (medida de segurança)
    processed_text = processed_text.replace('\\\\', '\\')

    # Passo 3: Converter blocos de equação padrão do LaTeX \[ ... \] para $$ ... $$
    processed_text = re.sub(r'\\\[(.*?)\\\]', r'$$\1$$', processed_text, flags=re.DOTALL)
    
    # Passo 4: Converter o formato inline \( ... \) para $ ... $
    processed_text = re.sub(r'\\\((.*?)\\\)', r'$\1$', processed_text, flags=re.DOTALL)

    return processed_text


def get_llm_response(prompt):
    """
    Envia um prompt para a API do LLM e retorna a resposta bruta e a processada.
    """
    headers = {"Content-Type": "application/json"}
    data = { "model": MODEL_NAME, "prompt": prompt, "stream": False }

    try:
        response = requests.post(OLLAMA_URL, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        response_json = response.json()
        raw_response = response_json.get("response", "N/A")
        processed_response = process_response_for_latex(raw_response)
        return raw_response, processed_response
    except requests.exceptions.RequestException as e:
        st.error(f"Erro de conexão com a API do LLM. Detalhes: {e}")
        return None, None
    except json.JSONDecodeError:
        st.error(f"A API retornou uma resposta inválida. Resposta: {response.text}")
        return None, None

# --- Interface Gráfica com Streamlit ---

st.set_page_config(page_title="Interface LLM adaptada para latex", layout="wide")
st.title("🤖 LLM Latex Viewer")
st.markdown("Faça uma pergunta matemática. A aplicação tentará formatar a resposta LaTeX para visualização.")

# Melhorando o prompt para guiar melhor o modelo
prompt_instruction = """
Para fórmulas matemáticas, use os delimitadores padrão do LaTeX:
- Para equações de bloco (em sua própria linha), use \\[ ... \\]
- Para matemática inline (dentro de um parágrafo), use \\( ... \\)
"""

prompt = st.text_area(
    "Digite sua pergunta aqui...",
    height=150,
    placeholder="Exemplo: Mostre-me a fórmula de Bhaskara em LaTeX."
)

if st.button("Enviar"):
    if prompt:
        full_prompt = f"{prompt}\n\n{prompt_instruction}"
        
        with st.spinner("O modelo está pensando..."):
            raw, processed = get_llm_response(full_prompt)
            
            if raw is not None:
                st.markdown("### Resposta Renderizada:")
                st.markdown(processed)

                with st.expander("🔍 Clique para ver as respostas Bruta e Processada"):
                    st.text("Resposta Bruta (do modelo):")
                    st.code(raw, language='text')
                    st.text("Resposta Processada (enviada para renderização):")
                    st.code(processed, language='markdown')
    else:
        st.warning("Por favor, digite uma pergunta.")