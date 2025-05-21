# from streamlit_extras.switch_page_button import switch_page
# # from dotenv import load_dotenv, find_dotenv
# from langchain.embeddings.openai import OpenAIEmbeddings
# from langchain.text_splitter import CharacterTextSplitter
# from langchain.document_loaders import TextLoader,DirectoryLoader
# from langchain.chains import ConversationalRetrievalChain
# from langchain.memory import ConversationBufferMemory
# from langchain.llms import OpenAI
# from langchain.vectorstores import FAISS
# import streamlit as st
# import os
# import pickle

# OPENAI_API_KEY = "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"

# embedding_file = 'Bot_folder/' + st.session_state.Bot_name + '/embedding.pkl'

# file_path = 'Bot_folder/' + st.session_state.Bot_name + "/memory.pkl"
# # Check if the file exists
# if not os.path.exists(file_path):
#     # Create the file
#     empty_data = 'None'
#     with open(file_path, "wb") as file:
#         # Write initial content to the file if needed
#         pickle.dump(empty_data,file)

# def main():
#     print('in main')
#     # Load the OpenAI key
#     os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

#     with st.chat_message("user"):
#         st.write("**Custom Speaking Bot** 👋")
    
#     with open(embedding_file, "rb") as f:
#         vectordb = pickle.load(f)


#     memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

#     with open(file_path, "rb") as file:
#         # Read the contents of the file
#         contents = pickle.load(file)

#     # Check if the contents of the file are empty
#     if contents == 'None' or len(contents.chat_memory.dict()['messages']) == 0:
#         print('in chain if')
#         chain = ConversationalRetrievalChain.from_llm(llm=OpenAI(temperature=0.7, api_key=OPENAI_API_KEY),verbose=True,
#                                                       retriever= vectordb.as_retriever(),memory = memory)
#     else:
#         print('in chain else')
#         print(contents)
#         memory = contents
#         chain = ConversationalRetrievalChain.from_llm(llm=OpenAI(temperature=0.7, api_key=OPENAI_API_KEY),verbose=True,
#                                                       retriever= vectordb.as_retriever(),memory = memory)


#     conversation = []
#     query = st.text_input(f"Ask a question.")
#     conversation.append(("User", query))

#     if query is not None and query !="":
#         if query.lower() in ["hi", "hello", "hey"]:
#             response = "Hello! How can I assist you today?"
#         else:
#             result = chain({"question": query})
#             response = result['answer']
#         conversation.append(("ChatBot", response))
#         for sender, message in conversation:
#             st.write(f"{sender}: {message}")
#     with open(file_path,'wb') as f:
#         pickle.dump(memory,f)


# if __name__=='__main__':
#     main()
    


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

# Load environment variables
load_dotenv()

# Get API key from environment variable or use fallback
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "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")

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
    # Set OpenAI API key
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