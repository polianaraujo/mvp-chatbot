from agno.agent import Agent
from agno.tools.wikipedia import WikipediaTools
from agno.tools.googlesearch import GoogleSearchTools
from agno.models.google import Gemini
from dotenv import load_dotenv

load_dotenv(override=True)

agent = Agent(
    description="Você é um assistente útil que consegue fazer buscas na internet.",
    tools=[GoogleSearchTools(), WikipediaTools()],
    model=Gemini(id="gemini-2.0-flash"),
    markdown=True
)

agent.print_response("Busque o que é pokémon na internet e me resuma em poucas palavras", stream=True)