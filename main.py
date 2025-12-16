"""Streamlit app for MCP AI Assistant with web search, weather, and time tools"""
import os
import streamlit as st
import asyncio
from dotenv import load_dotenv
from mcp_server.client import agents
from langchain.chat_models import init_chat_model

# Load environment variables (including LangSmith config)
load_dotenv()

if "messages" not in st.session_state:
    st.session_state.messages = []


def main():
    st.title("🤖 AI Assistant with Web Search")
    st.markdown("Ask me anything! I can search the web for current information.")
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Settings")
        
        provider = st.selectbox("LLM Provider", ["Ollama", "Azure OpenAI"])
        
        if provider == "Ollama":
            model = st.text_input("Model", "llama3.2")
            url = st.text_input("Base URL", "http://localhost:11434")
        else:
            deployment = st.text_input("Deployment Name", "gpt-4")
            endpoint = st.text_input("Endpoint", "https://your-resource.openai.azure.com/")
        
        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()
        
        st.divider()
        st.header("💡 Try asking:")
        examples = [
            "What's happening in tech news today?",
            "Search for latest AI developments",
            "What are the top stories right now?",
            "Find information about climate change",
            "Latest developments in quantum computing"
        ]
        for ex in examples:
            if st.button(ex, key=ex):
                st.session_state.messages.append({"role": "user", "content": ex})
                st.rerun()
    
    # Display chat
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask anything..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)
        
        with st.chat_message("assistant"):
            with st.spinner("🔍 Thinking..."):
                try:
                    # Initialize LLM
                    if provider == "Ollama":
                        llm = init_chat_model(model=model, model_provider="ollama", base_url=url)
                    else:
                        llm = init_chat_model(model=deployment, model_provider="azure_openai", azure_endpoint=endpoint)
                    
                    # Get response
                    response = asyncio.run(agents(llm, prompt))
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    error = f"❌ Error: {str(e)}"
                    st.error(error)
                    st.session_state.messages.append({"role": "assistant", "content": error})


if __name__ == "__main__":
    main()


