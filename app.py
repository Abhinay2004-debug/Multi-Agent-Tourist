import streamlit as st
from agents.parent_agent import TourismAgent

# Page configuration
st.set_page_config(
    page_title="Tourism AI Agent",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS removed to fix theming issues


st.title("🌍 Tourism AI Agent")
st.markdown("### Your personal travel companion")

# Initialize the agent
if "agent" not in st.session_state:
    st.session_state.agent = TourismAgent()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! 👋 I'm your Tourism AI Agent. I can help you check the weather ☀️ or suggest amazing places to visit 🏛️. Where are you planning to go?"}
    ]

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    avatar = "🧑‍💻" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask me about a place..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message in chat message container
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant", avatar="🤖"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            with st.spinner("Thinking..."):
                # Get response from agent
                response = st.session_state.agent.process_request(prompt)
            
            # Simulate stream (optional, but here just displaying directly)
            message_placeholder.markdown(response)
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            error_message = f"An error occurred: {str(e)}"
            message_placeholder.error(error_message)
