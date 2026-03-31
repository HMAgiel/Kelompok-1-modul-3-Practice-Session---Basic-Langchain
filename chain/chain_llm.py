from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os


load_dotenv()
os.environ['OPENAI_API_KEY']

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.1,
    max_tokens=1000,
    timeout=30
)
def chain_output(prompt, topic):
    # CHAIN
    
    
    chain = prompt | llm
    
    response = chain.invoke({"topic": topic})
    
    return response