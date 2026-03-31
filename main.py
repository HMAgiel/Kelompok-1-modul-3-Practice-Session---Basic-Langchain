from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

# dummy prompt
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} like I'm 10 years old."
)

# LLM
llm = ChatOpenAI()

# CHAIN
chain = prompt | llm

# test run
if __name__ == "__main__":
    user_input = input("Enter topic: ")
    response = chain.invoke({"topic": user_input})
    print(response.content)