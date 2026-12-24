from dotenv import load_dotenv
load_dotenv()
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


prompt_template=ChatPromptTemplate.from_template(
    "explain {topic} in simple term"
)

model =  ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser=StrOutputParser()

chain =prompt_template|model|parser

result =chain.invoke({
    "topic":"langchain"
})

print(result)
