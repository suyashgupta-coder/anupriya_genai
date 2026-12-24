from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

primary_llm =ChatGoogleGenerativeAI(model="gemini-3.2-flash-lite")
backup_llm=ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

# Step 3: Create prompt
prompt = ChatPromptTemplate.from_messages([
    ("human", "Explain {topic} in simple words")
])

# Step 4: Create primary chain
primary_chain = prompt | primary_llm | StrOutputParser()

# Step 5: Create backup chain
backup_chain = prompt | backup_llm | StrOutputParser()

final_chain = primary_chain.with_fallbacks([
    backup_chain
])

response = final_chain.invoke({
    "topic": "Generative AI"
})

print(response)