from dotenv import load_dotenv

load_dotenv()


#Using chat prompt templetes
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser

class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    ('system',"""
Extract movie information from the paragraph
     {format_instructions}
"""),
("human","{paragraph}")
])

para = input("Enter your paragraph: ")

final_prompt = prompt.invoke(
    {'paragraph' : para,
    'format_instructions' : parser.get_format_instructions()}
    
)


model = ChatMistralAI(model = "mistral-small-latest")

response = model.invoke(final_prompt)
   
print(response.content)