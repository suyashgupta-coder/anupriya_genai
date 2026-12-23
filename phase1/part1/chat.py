from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI

#way1 Model class 
# model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")
# res = model.invoke("tell me about virat kholi")
# print(res.text)

#way2 
# from langchain.chat_models import init_chat_model
# model =init_chat_model("groq:openai/gpt-oss-120b")
# res = model.invoke("tell me about virat kholi")
# print(res.text)

# Huggingface api 
# from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
# llm = HuggingFaceEndpoint(
#     repo_id="openai/gpt-oss-120b"
# )
# model =ChatHuggingFace(llm=llm)
# res = model.invoke("tell me few good place in USA ")
# print(res.content)

# locally downloading the model using hugging face 
from langchain_huggingface import HuggingFacePipeline
from transformers import pipeline

model = HuggingFacePipeline(
    pipeline=pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-0.5B-Instruct"
    )
)
res = model.invoke("tell me few good place in USA ")
print(res)