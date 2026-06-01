import streamlit as st
import requests

st.title("Hello I'm Nova - Your AI Buddy 🙌🏼")
st.markdown("Ask me anything! I'm here to help you with all your questions and tasks. Just type in your query!")

# -----------------------------
# Config
# -----------------------------
MODEL_NAME = "phi3"
URL = "http://localhost:11434/api/generate"
TIMEOUT = 3000  

# -----------------------------
# Session state
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "cache" not in st.session_state:
    st.session_state.cache = {}

# -----------------------------
# Display chat history
# -----------------------------
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# -----------------------------
# Ollama function
# -----------------------------
def ask_ollama(prompt):

    # cache for instant response
    if prompt in st.session_state.cache:
        return st.session_state.cache[prompt]

    try:
        response = requests.post(
            URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=TIMEOUT
        )

        # safe JSON parsing
        try:
            data = response.json()
        except:
            return "Error: Invalid response"

        # ⚡ correct response handling
        reply = data.get("response")

        if not reply:
            return f"Error: Unexpected response → {data}"

        # cache result
        st.session_state.cache[prompt] = reply

        return reply

    except requests.exceptions.Timeout:
        return "Error: Model is taking too long. Please try again later."

    except Exception as e:

        return f"Error: {str(e)}"

# -----------------------------
# User input
# -----------------------------
prompt = st.chat_input("Ask Anything")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    with st.spinner("🤔 Mmmm Let me think..."):
        reply = ask_ollama(prompt)

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)

    #streamlit run app.py