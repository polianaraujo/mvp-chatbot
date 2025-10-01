from http import client
import streamlit as st
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.google import Gemini
from agno.tools.googlesearch import GoogleSearchTools

from dotenv import load_dotenv
load_dotenv(override=True)

db = SqliteDb(db_file="memoria.db")

agent = Agent(
    description="Você é um assistente que conhece consegue fazer buscas na internet",
    model=Gemini(id="gemini-2.0-flash"),
    tools=[GoogleSearchTools()],
    db=db,
    user_id="usuario_123",
    enable_user_memories=True,
    markdown=True,
)

with st.form("chat_form"):
    user_input = st.text_area("Digite sua mensagem:")
    submit_button = st.form_submit_button("Enviar")

    if submit_button:
        response = agent.run(user_input)
        st.markdown("**Resposta do modelo:**")
        st.markdown(response.content)
