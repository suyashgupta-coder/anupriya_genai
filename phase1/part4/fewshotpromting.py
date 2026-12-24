from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import(
    ChatPromptTemplate,FewShotChatMessagePromptTemplate
)

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)

examples = [
    {
        "input": "I love this product",
        "output": "Positive"
    },
    {
        "input": "This product is very bad",
        "output": "Negative"
    },
    {
        "input": "The service is excellent",
        "output": "Positive"
    }
]

example_prompt =ChatPromptTemplate.from_messages(
    [
        ("human","{input}"),
        ("ai","{output}")

    ]
)

few_shot_prompt =FewShotChatMessagePromptTemplate(
    examples=examples,
    example_prompt=example_prompt
)


final_prompt= ChatPromptTemplate.from_messages([
    ("system","classify the message as Positive or Negetive"),
    few_shot_prompt,
    ("human","{input}")
])

chain=final_prompt|llm 

response = chain.invoke({
    "input": "I am very happy with the service"
})

print(response.text)