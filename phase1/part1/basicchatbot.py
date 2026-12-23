from google import genai
from dotenv import load_dotenv
load_dotenv()

import os 
api= os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=api)

#memory 
chat_history =[]

print("_____Hiiiii i am a chatbot  press 0 to exit______")

while True:
    prompt = input("\n YOU: ").strip()
    if prompt == "0":
        print("Thanks for using my chatbot ")
        break 
   

    chat_history.append(
        {
            "role":"user",
            "parts":[{"text":prompt}]
        }
    )

    res=client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=chat_history
    )

    bot_res=res.text
    print("\nBOT:",bot_res)

    chat_history.append({
        "role":"model",
        "parts":[{"text":bot_res}]
        })
