import streamlit as st
from agents.file_manager_agent import file_manager_agent

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = file_manager_agent

if "message_history" not in st.session_state:
    st.session_state.message_history = None

agent = st.session_state.agent

st.title("File Manager Assistant")

# Display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

prompt = st.chat_input("Ask about files, contents...")

if prompt:
    # Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = agent.run_sync(
                prompt, message_history=st.session_state.message_history
            )
            response = str(result)
            st.markdown(response)

    # Update chat history in session
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.session_state.message_history = result.new_messages()
