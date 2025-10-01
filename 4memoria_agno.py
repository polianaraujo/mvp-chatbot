from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.google import Gemini
from dotenv import load_dotenv
load_dotenv(override=True)

db = SqliteDb(db_file="agno.db")

agent = Agent(
    model=Gemini(id="gemini-2.0-flash"),
    db=db,
    enable_user_memories=True, # This enables Memory for the Agent
    markdown=True,
    user_id="poliana"
)

agent.print_response("Vamos falar sobre Pokémon", stream=True)
agent.print_response("Quem é o Ash Ketchum?", stream=True)
agent.print_response("Sobre o que estamos falando?", stream=True)