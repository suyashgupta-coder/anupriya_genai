from dotenv import load_dotenv
load_dotenv()
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnableParallel,RunnableLambda


short_prompt=ChatPromptTemplate.from_template(
    # "short":{"topic":"langchain"},
    "explain {topic} in  short but it should be in simple term"
)
long_prompt=ChatPromptTemplate.from_template(
    "explain {topic} in ditail but it should be in simple term"
)

model =  ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser=StrOutputParser()

chain =RunnableParallel({
          # "short":{"topic":"langchain"},
    "short":RunnableLambda(lambda x:x['short'] )|short_prompt|model|parser,
    "detail":RunnableLambda(lambda x:x['detail'] )|long_prompt|model|parser
})

result =chain.invoke({
   "short":{"topic":"langchain"},
   "detail":{"topic":"langgraph"}
})

print("Short Explanation",result['short'])
print(" detailed explanation", result['detail'])



# from langchain_core.runnables import RunnableLambda
# runnable =RunnableLambda(lambda x:x.upper())
# result = runnable.invoke("hello")