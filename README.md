# 💬 Ollama Chat (Local)

A simple **Streamlit-based chat interface** for interacting with a locally running **Ollama model** (e.g., Llama 3).

## 🚀 Features
- Chat UI built with [Streamlit](https://streamlit.io/)
- Connects to [Ollama](https://ollama.ai/) running locally on `http://localhost:11434`
- Maintains chat history using Streamlit session state
- Streams responses from the model for a conversational experience

---

## 📦 Installation

1. **Clone this repository**
   ```bash
   git clone https://github.com/raghavendrarpk/Create-you-own-llm.git
   cd Create-you-own-llm

2. Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows

3. Requirements

Python 3.8+
 Ollama
 installed and running locally
 Start Ollama with:
 ```bash
 ollama run llama3

 install necessary pacages

 pip install streamlit requests


Then run you streamlit file 
streamlit run server.py




