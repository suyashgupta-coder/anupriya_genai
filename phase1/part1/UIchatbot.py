from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

PERSONALITIES = {
    "Funny": {
        "icon": "😂",
        "prompt": "You are a funny chatbot who responds with humor",
    },
    "Angry": {
        "icon": "😠",
        "prompt": "You are a angry chatbot who responds with irritated tone",
    },
    "Sad": {
        "icon": "😢",
        "prompt": "You are a sad chatbot who responds in a melancholic tone",
    },
    "Romantic": {
        "icon": "😍",
        "prompt": "You are a romantic chatbot who responds in a romantic tone",
    },
}

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")


@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


def start_chat(personality):
    """Begin a fresh conversation with the given personality."""
    st.session_state.personality = personality
    st.session_state.messages = [
        SystemMessage(content=PERSONALITIES[personality]["prompt"])
    ]


with st.sidebar:
    st.title("🤖 AI Chatbot")
    choice = st.radio(
        "Choose personality",
        list(PERSONALITIES),
        format_func=lambda name: f"{PERSONALITIES[name]['icon']} {name}",
    )
    if st.button("New chat", use_container_width=True):
        start_chat(choice)
    st.caption("Changing the personality starts a new chat.")

# First load, or the personality was changed: start over.
if st.session_state.get("personality") != choice:
    start_chat(choice)

bot_icon = PERSONALITIES[choice]["icon"]
st.header(f"{bot_icon} {choice} chatbot")

# Replay the conversation so far (the system message stays hidden).
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        st.chat_message("user").write(message.content)
    elif isinstance(message, AIMessage):
        st.chat_message("assistant", avatar=bot_icon).write(message.content)

if prompt := st.chat_input("Type your message"):
    st.chat_message("user").write(prompt)
    st.session_state.messages.append(HumanMessage(content=prompt))

    with st.chat_message("assistant", avatar=bot_icon):
        try:
            with st.spinner("Thinking..."):
                res = get_model().invoke(st.session_state.messages)
        except Exception as error:
            # Drop the unanswered message so the history stays user/bot paired.
            st.session_state.messages.pop()
            st.error(f"Could not get a reply: {error}")
        else:
            st.write(res.text)
            st.session_state.messages.append(AIMessage(content=res.text))
