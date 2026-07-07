from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model('mistral-small-latest')

responce = model.invoke("what is football? ")

print(responce.content)