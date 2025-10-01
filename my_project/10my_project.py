from agno.agent import Agent
from agno.tools.postgres import PostgresTools
from agno.models.google import Gemini
from dotenv import load_dotenv

load_dotenv(override=True)

postgres_tools = PostgresTools(
    host="localhost",
    port=5555,
    db_name="airbnb_db",
    user="myuser",
    password="mypassword"
)

agent = Agent(
    description=(
        "Você é um assistente SQL. "
        "Regras IMPORTANTES: "
        "1. Receba uma pergunta do usuário. "
        "2. Crie a query SQL correta. "
        "3. Use SEMPRE a ferramenta `run_query` do PostgresTools para EXECUTAR a query. "
        "4. Responda ao usuário em linguagem natural, usando APENAS o resultado da query. "
        "NUNCA devolva SQL no texto final."
    ),
    tools=[postgres_tools],
    model=Gemini(id="gemini-2.0-flash"),
    markdown=True
    # allow_code_execution=True  # garante execução de ferramentas
)

# agent.print_response("Quantos imóveis estão cadastrados na tabela airbnb?", stream=True)
# agent.print_response("Na tabela airbnb, qual o número médio de pessoas que os imóveis acomodam (coluna accommodates)?", stream=True)
# agent.print_response("Na tabela airbnb, liste os 3 imóveis (id) que possuem mais de 2 quartos (bedrooms).", stream=True)
agent.print_response("Na tabela 'airbnb', conte quantos e quais (id) imóveis existem onde a coluna 'price' é igual a 800.", stream=True)