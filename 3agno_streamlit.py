import streamlit as st
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini

load_dotenv(override=True)

agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    markdown=True,
)

st.title("Chatbot com Agno + Gemini")
st.markdown("Digite uma mensagem e receba uma resposta do modelo Gemini via Agno")

# Guardar histórico da conversa na sessão do Streamlit
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Mostrar histórico
for role, text in st.session_state["messages"]:
    if role == "user":
        st.markdown(f"**Você:** {text}")
    else:
        st.markdown(f"**Agno/Gemini:** {text}")

with st.form("chat_form"):
    user_input = st.text_area("Digite sua mensagem:")
    submit_button = st.form_submit_button("Enviar")

    if submit_button and user_input.strip():
        st.session_state["messages"].append(("user", user_input))

        response = agent.run(user_input)

        st.session_state["messages"].append(("assistant", response.content))

        st.rerun()

# printa mas nao tem acesso a histórico

# streamlit