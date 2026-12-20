import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="Chatbot", page_icon="💬")
st.title("Chatbot")


@st.cache_resource
def get_client():
    return genai.Client()


if "messages" not in st.session_state:
    st.session_state.messages = []

if "conversations" not in st.session_state:
    st.session_state.conversations = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if st.button("Clear conversation"):
    st.session_state.messages = []
    st.session_state.conversations = []
    st.rerun()

prompt = st.chat_input("Ask something")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.conversations.append({
        "type": "text",
        "text": f"User: {prompt}",
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        response = get_client().interactions.create(
            model="gemini-helium",
            input=st.session_state.conversations,
        )
        reply = response.output_text
    except Exception as exc:
        reply = "Sorry, I encountered an error while processing your request."
        st.error(f"Error occurred: {exc}")

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.session_state.conversations.append({
        "type": "text",
        "text": f"Assistant: {reply}",
    })

    with st.chat_message("assistant"):
        st.markdown(reply)