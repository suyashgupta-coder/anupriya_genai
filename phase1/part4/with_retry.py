from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

model =  ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")

prompt = ChatPromptTemplate.from_messages([
    ("human","explain {topic} in simple words")
])

parser=StrOutputParser()
chain = prompt|model|parser

retry_chain = chain.with_retry(
    stop_after_attempt=3,
    wait_exponential_jitter=True
)

res = retry_chain.invoke({
    "topic":"Python"
})

print(res)
