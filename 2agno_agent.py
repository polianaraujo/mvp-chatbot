from agno.agent import Agent
from agno.models.google import Gemini

from dotenv import load_dotenv
load_dotenv(override=True)

agent = Agent(
    description="Você é um assistente útil que responde perguntas de forma concisa.",
    model=Gemini(id="gemini-2.0-flash"),
    markdown=True,
)

agent.print_response("Me diga o nome de um estado brasileiro que não possui a letra a", stream=True)

# python3 2agno_agent.py