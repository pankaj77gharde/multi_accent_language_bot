
import streamlit as st
import os
import pickle
from dotenv import load_dotenv
from streamlit_extras.switch_page_button import switch_page
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.chat_models import ChatOpenAI
from langchain.vectorstores import FAISS

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sk-proj-********************************")

# Initialize session state if needed
if 'Bot_name' not in st.session_state:
    st.error("Bot name not set. Please go back to the main page.")
    if st.button("Return to main page"):
        switch_page("main")
    st.stop()

# Path to the embedding file
embedding_file = f'Bot_folder/{st.session_state.Bot_name}/embedding.pkl'
file_path = f'Bot_folder/{st.session_state.Bot_name}/memory.pkl'

# Initialize memory file if it doesn't exist
if not os.path.exists(file_path):
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "wb") as file:
            pickle.dump('None', file)
    except Exception as e:
        st.error(f"Error initializing memory file: {e}")

def main():
    os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

    # Display bot header
    with st.chat_message("user"):
        st.write("**Custom Speaking Bot** 👋")
    
    # Load embeddings
    try:
        with open(embedding_file, "rb") as f:
            vectordb = pickle.load(f)
    except FileNotFoundError:
        st.error(f"Embedding file not found: {embedding_file}")
        st.error("Please go back and create embeddings first.")
        if st.button("Return to main page"):
            switch_page("main")
        st.stop()
    except Exception as e:
        st.error(f"Error loading embeddings: {e}")
        if st.button("Return to main page"):
            switch_page("main")
        st.stop()

    # Initialize or load memory
    try:
        with open(file_path, "rb") as file:
            contents = pickle.load(file)
        
        # Initialize the memory
        memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        
        # Build the chain based on existing memory
        if contents == 'None':
            # New conversation
            chain = ConversationalRetrievalChain.from_llm(
                llm=ChatOpenAI(temperature=0.7, model_name='gpt-3.5-turbo', openai_api_key=OPENAI_API_KEY),
                retriever=vectordb.as_retriever(search_kwargs={"k": 4}),
                memory=memory,
                verbose=False
            )
        else:
            # Continue existing conversation
            memory = contents
            chain = ConversationalRetrievalChain.from_llm(
                llm=ChatOpenAI(temperature=0.7, model_name='gpt-3.5-turbo', openai_api_key=OPENAI_API_KEY),
                retriever=vectordb.as_retriever(search_kwargs={"k": 4}),
                memory=memory,
                verbose=False
            )
    except Exception as e:
        st.error(f"Error initializing chat: {e}")
        if st.button("Return to main page"):
            switch_page("main")
        st.stop()

    # Initialize conversation history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    query = st.chat_input("Ask a question.")
    
    if query:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": query})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(query)
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    if query.lower() in ["hi", "hello", "hey"]:
                        response = "Hello! How can I assist you today?"
                    else:
                        result = chain({"question": query})
                        response = result['answer']
                    
                    # Display response
                    st.markdown(response)
                    
                    # Save to chat history
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                    # Save memory
                    with open(file_path, 'wb') as f:
                        pickle.dump(memory, f)
                except Exception as e:
                    st.error(f"Error generating response: {e}")
                    response = f"I'm sorry, I encountered an error: {str(e)}"
                    st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == '__main__':
    main()