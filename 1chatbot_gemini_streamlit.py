from google import genai
import streamlit as st
from dotenv import load_dotenv

load_dotenv(override=True)
client = genai.Client()

st.title("Chatbot com Gemini 2.5")
st.markdown("Digite uma mensagem e receba uma resposta do modelo Gemini 2.5")

with st.form("chat_form"):
    user_input = st.text_area("Digite sua mensagem:")
    submit_button = st.form_submit_button("Enviar")

    if submit_button:
        response = client.models.generate_content(
            model="gemini-2.5-flash", contents=user_input
        )
        st.markdown("**Resposta do modelo:**")
        st.markdown(response.text)
        
# streamlit run 