from dotenv import load_dotenv
from pathlib import Path
from langchain_openrouter import ChatOpenRouter
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from uuid import uuid4
import warnings

warnings.filterwarnings(
    "ignore",
    message="The v3 streaming protocol on Pregel is experimental."
)

load_dotenv(Path(__file__).with_name(".env"))

@tool("ConvertToEuros" ,description="""convertie en euro une devise donné""")
def convert_to_euros(amount: float ,currency: str) :
    rates = {"USD":0.92 , "GBP":1.17 , "CAD": 0.68 }
    rate = rates.get(currency.upper() , 1.0)
    return f"{amount} {currency.upper()} = {round(amount * rate, 2)} EUR"

session_id = str(uuid4())

model = init_chat_model(model = "openrouter:openrouter/free",
                        max_tokens= 20000,
                        temperature = 0.7,
                        session_id = session_id,
                        checkpointer = InMemorySaver(),
                        )

agent = create_agent(
 model = model,
 tools=[convert_to_euros],
 system_prompt="tu es un assistant utile.",

) 

stream = agent.stream_events(
    {"messages": [{"role": "user", "content": "cv toi?"}] } , version= "v3"
)

for message in stream.messages:
    for delta in message.text:
        print(delta,end="",flush=True);

print()