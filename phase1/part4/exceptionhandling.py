from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)

try:
    res=llm.invoke("Explain Python in simple words")
    print(res.text)
except Exception as e:
    print("Something went wrong!")
    print("Error",e)