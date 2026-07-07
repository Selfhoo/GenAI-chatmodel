from dotenv import load_dotenv

load_dotenv()

#importing API
from langchain.chat_models import init_chat_model
#three roles
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage 

model = init_chat_model('mistral-small-latest')


print("Choose your AI mode")
print("press 1 for Angry mode")
print("press 2 for sad mode")
print("press 3 for funny mode")

Choice = int(input("Enter your number: "))

if Choice == 1:
    mode = "Your are an Angry AI , reply in angry tone"
elif Choice == 2:
    mode = "Your are a Sad AI, reply in Sag and grief tone"
elif Choice == 3:
    mode = 'Your are a Funny AI'

messages=[
    SystemMessage(content = mode)
]

print("-------------------Welcome type 0 to exit the app-------")

while True:
    prompt= input("You: ")
    messages.append(HumanMessage(content=prompt))
    if prompt == 0:
        break
    responce = model.invoke(messages)
    messages.append(AIMessage(content=(responce.content)))
    print(responce.content) 