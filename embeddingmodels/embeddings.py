from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import MistralAIEmbeddings

embeddings = MistralAIEmbeddings(
    model = 'mistral-embed-2312',
    dimensions = 64
)

vector = embeddings.embed_query('')

print(vector)

