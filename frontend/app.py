
import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api/v1/chat"

st.set_page_config(
    page_title="AI SQL Query Assistant",
    page_icon="🗄️",
    layout="centered"
)

st.title("🗄️ AI SQL Query Assistant")
st.caption("Ask questions about your business data in plain English.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if question := st.chat_input("Ask something about your database..."):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing your data..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()
                answer = response.json()["answer"]

            except requests.RequestException:
                answer = "Unable to connect to the backend. Please make sure the FastAPI server is running."

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
