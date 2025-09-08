# LLM LaTeX Viewer

**Visualize as respostas LaTeX do seu LLM local da maneira correta.**

**LLM LaTeX Viewer** é uma interface web simples, construída com Streamlit, que resolve um problema comum para quem executa LLMs localmente: a visualização de saídas complexas, especialmente fórmulas matemáticas em LaTeX. Com esta ferramenta, você obtém respostas claras e renderizadas diretamente no seu navegador.

## 🚀 O Problema

Ao interagir com LLMs locais (via Ollama, por exemplo) pelo terminal, as respostas que contêm LaTeX ou Markdown complexo são exibidas como código-fonte bruto. Isso torna a leitura de equações matemáticas, tabelas e outros elementos formatados praticamente impossível.

## ✨ A Solução

Este projeto fornece uma interface web que atua como um front-end para o seu LLM local. Ele envia seu prompt para o modelo, recebe a resposta bruta e, o mais importante, possui uma **lógica de processamento inteligente** para limpar e formatar a resposta antes de exibi-la. O resultado é uma visualização limpa e correta, exatamente como deveria ser.

## 🌟 Funcionalidades

- **Interface**: Front-end simples para você focar na interação com o modelo.
- **Renderização Nativa de LaTeX e Markdown**: Visualize frações, integrais e textos formatados.
- **Processamento Inteligente de Respostas**: Corrige automaticamente inconsistências de formatação comuns em diferentes LLMs (blocos de código indesejados, delimitadores LaTeX incorretos, etc.).
- **Compatível com Qualquer Modelo Ollama**: Troque de modelo facilmente alterando apenas uma linha no código.
- **Ferramenta de Depuração**: Expanda uma seção para ver a resposta "bruta" do modelo versus a resposta "processada", facilitando a adaptação para novos modelos.

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python
- **Interface Web**: Streamlit
- **Servidor de LLM Local**: Ollama
- **Comunicação com a API**: Requests

## ⚙️ Instalação e Configuração

Siga estes passos para rodar o LLM LaTeX Viewer na sua máquina.

### Pré-requisitos

1.  **Python 3.8+**: [Instale o Python](https://www.python.org/downloads/).
2.  **Ollama**: É necessário ter o [Ollama](https://ollama.com/) instalado e rodando.
3.  **Um Modelo LLM**: Baixe um modelo para usar. Este projeto foi desenvolvido e testado com `deepseek-coder-v2`, mas funciona com outros.
    ```bash
    # Exemplo para baixar um modelo
    ollama pull deepseek-coder-v2
    ```

### Passos para a Instalação

1.  **Clone este repositório:**
    ```bash
    git clone https://github.com/SEU-USUARIO/llm-latex-viewer.git
    cd llm-latex-viewer
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```bash
    # Para macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # Para Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Como Usar

1.  **Garanta que o Ollama esteja rodando** em segundo plano.

2.  **Inicie o aplicativo Streamlit** a partir do terminal:
    ```bash
    streamlit run main.py
    ```
    *(Renomeie `main.py` se o seu arquivo principal tiver outro nome.)*

3.  **Abra o navegador**: O Streamlit abrirá uma nova aba no seu navegador no endereço `http://localhost:8501`.

4.  **Converse com seu LLM!** Digite um prompt que peça por uma fórmula matemática.

## 🔧 Como Mudar o Modelo LLM

1.  **Baixe o novo modelo** com `ollama pull nome-do-modelo`.
2.  **Verifique o nome exato** com `ollama list`.
3.  **Abra o arquivo `app.py`** e altere a variável `MODEL_NAME`:

    ```python
    # Altere esta linha com o nome exato do seu modelo
    MODEL_NAME = "seu-novo-modelo:latest"
    ```
4.  Reinicie o aplicativo Streamlit.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.
