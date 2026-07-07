from dotenv import load_dotenv
import streamlit as st

from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)

# Load environment variables
load_dotenv()

# Initialize model
model = init_chat_model("mistral-small-latest")

# Page config
st.set_page_config(
    page_title="Mood AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Mood AI Chatbot")

# Sidebar
st.sidebar.header("Choose AI Mode")

mode_option = st.sidebar.radio(
    "Select Mode",
    ["Angry 😡", "Sad 😢", "Funny 😂"]
)

# Define system prompt
if mode_option == "Angry 😡":
    system_prompt = "You are an Angry AI. Reply in an angry tone."
elif mode_option == "Sad 😢":
    system_prompt = "You are a Sad AI. Reply in a sad and grief-filled tone."
else:
    system_prompt = "You are a Funny AI. Reply in a humorous and funny way."

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=system_prompt)
    ]

# Reset chat when mode changes
if "current_mode" not in st.session_state:
    st.session_state.current_mode = mode_option

if st.session_state.current_mode != mode_option:
    st.session_state.current_mode = mode_option
    st.session_state.messages = [
        SystemMessage(content=system_prompt)
    ]

# Display chat history
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.write(user_input)

    st.session_state.messages.append(
        HumanMessage(content=user_input)
    )

    # Get AI response
    response = model.invoke(st.session_state.messages)

    # Store AI response
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    # Display AI response
    with st.chat_message("assistant"):
        st.write(response.content)