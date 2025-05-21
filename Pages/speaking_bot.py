# import streamlit as st
# import os
# import openai
# import pickle
# import speech_recognition as sr
# import pyttsx3
# from langchain.embeddings.openai import OpenAIEmbeddings
# # from dotenv import load_dotenv, find_dotenv
# from langchain.text_splitter import CharacterTextSplitter
# from langchain.document_loaders import TextLoader, DirectoryLoader
# from langchain.chains import ConversationalRetrievalChain
# from langchain.memory import ConversationBufferMemory
# from langchain.llms import OpenAI
# from langchain.vectorstores import FAISS
# from gtts import gTTS

# import azure.cognitiveservices.speech as speechsdk

# # This example requires environment variables named "SPEECH_KEY" and "SPEECH_REGION"
# SPEECH_KEY = "21914438a7bd4a64a100c80350775b70" #"f03efb2657b548a4a7c0d3cd404d973a"
# SPEECH_REGION = "centralus"
# speech_config = speechsdk.SpeechConfig(subscription=SPEECH_KEY, region=SPEECH_REGION)
# audio_config = speechsdk.audio.AudioOutputConfig(use_default_speaker=True)


# # Constants
# embedding_file = 'Bot_folder/' + st.session_state.Bot_name + '/embedding.pkl'
# FILE_PATH = 'Bot_folder/' + st.session_state.Bot_name + "/"+"memory.pkl" # old commented ########## testing 
# mp3_path = 'Bot_folder/' + st.session_state.Bot_name + "/output.mp3"
# OPENAI_API_KEY = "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"

# def load_memory(FILE_PATH):
#     if not os.path.exists(FILE_PATH):
#         with open(FILE_PATH, "wb") as file:
#             pickle.dump(None, file)
#     with open(FILE_PATH, "rb") as file:
#         return pickle.load(file)

# def save_memory(memory):
#     with open(FILE_PATH, 'wb') as f:
#         pickle.dump(memory, f)

# def whisper(audio, selected_language_input):
#     openai.api_key  = OPENAI_API_KEY
#     with open('speech.wav','wb') as f:
#         f.write(audio.get_wav_data())
#     speech = open('speech.wav', 'rb')
#     model_id = "whisper-1"
#     completion = openai.Audio.transcribe(
#         model=model_id,
#         file=speech,
#         language=selected_language_input
#     )
#     response = completion['text']
#     # print(selected_language_input)
#     # print(response)
#     return response    


# def recognize_speech(selected_language_input):
#     r = sr.Recognizer()
#     mic = sr.Microphone(device_index=0)
#     r.dynamic_energy_threshold=False
#     r.energy_threshold = 150 # 300 is the default value of the SR library

#     with mic as source:
#         st.write("Speak something...")
#         audio = r.listen(source)
#         st.write("Done listening.")
#     try:
#         # query = r.recognize_google(audio, language=selected_language_input, show_all=False)
#         query = whisper(audio, selected_language_input)
#         return query
#     except sr.UnknownValueError:
#         st.write("Sorry, I could not understand.")
#         return None
#     except sr.RequestError:
#         st.write("Sorry, there was an error with the speech recognition service.")
#         return None

# def text_to_speech(text):
#     engine = pyttsx3.init()
#     engine.setProperty('voice', 'hindi')
#     engine.say(text)
#     engine.runAndWait()
    
# def generate_response(prompt, vectordb,FILE_PATH, OPENAI_API_KEY):
#     # import os
#     # os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
#     # openai.api_key = OPENAI_API_KEY
#     #########################################
#     memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

#     # Read the contents of the history
#     contents = load_memory(FILE_PATH)

#     # Check if the contents of the file are empty
#     if contents == 'None' or len(contents.chat_memory.dict()['messages']) == 0:
#         print('in chain if')
#         chain = ConversationalRetrievalChain.from_llm(llm=OpenAI(temperature=0.7, model_name='gpt-3.5-turbo', api_key=OPENAI_API_KEY),verbose=False,
#                                                       retriever= vectordb.as_retriever(),memory = memory)
#     else:
#         print('in chain else')
#         print(contents)
#         memory = contents
#         chain = ConversationalRetrievalChain.from_llm(llm=OpenAI(temperature=0.7, model_name='gpt-3.5-turbo', api_key=OPENAI_API_KEY),verbose= False,
#                                                       retriever= vectordb.as_retriever(),memory = memory)
#     result = chain({"question": prompt})
#     return result['answer'] , memory

# # def generate_response(prompt, vectordb, FILE_PATH, OPENAI_API_KEY):
# #     import os
# #     from langchain.chat_models import ChatOpenAI
# #     from langchain.embeddings.openai import OpenAIEmbeddings
    
# #     # Set environment variable
# #     os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
    
# #     # Correct way to initialize embeddings - use openai_api_key directly
# #     embeddings = OpenAIEmbeddings(
# #         openai_api_key=OPENAI_API_KEY  # This is the correct parameter
# #     )
    
# #     # Configure the retriever properly
# #     retriever = vectordb.as_retriever(
# #         search_kwargs={"k": 4}  # Specify k to return top 4 documents
# #     )
    
# #     memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
# #     contents = load_memory(FILE_PATH)
    
# #     # For the LLM, the parameter might be api_key or openai_api_key depending on version
# #     try:
# #         # Try the newer parameter style
# #         llm = ChatOpenAI(
# #             temperature=0.7, 
# #             model_name='gpt-3.5-turbo',
# #             openai_api_key=OPENAI_API_KEY
# #         )
# #     except:
# #         # Fall back to the older style
# #         llm = ChatOpenAI(
# #             temperature=0.7, 
# #             model_name='gpt-3.5-turbo',
# #             api_key=OPENAI_API_KEY
# #         )
    
# #     # Create the chain
# #     if contents == 'None' or len(contents.chat_memory.dict()['messages']) == 0:
# #         chain = ConversationalRetrievalChain.from_llm(
# #             llm=llm,
# #             retriever=retriever,
# #             memory=memory
# #         )
# #     else:
# #         memory = contents
# #         chain = ConversationalRetrievalChain.from_llm(
# #             llm=llm,
# #             retriever=retriever,
# #             memory=memory
# #         )
    
# #     # Execute with error handling
# #     try:
# #         result = chain({"question": prompt})
# #         return result["answer"], memory
# #     except Exception as e:
# #         import traceback
# #         print(f"Detailed error: {e}")
# #         print(traceback.format_exc())
# #         return f"Error: {str(e)}", memory

# def main():

#     #__ = load_memory()
#     OPENAI_API_KEY= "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"
#     os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY
#     openai.api_key = OPENAI_API_KEY

#     with open(embedding_file, "rb") as f:
#         vectordb = pickle.load(f)

#     with st.chat_message("user"):
#         st.write("**Custom Speaking Bot** 👋")
    
#     # Define the custom CSS style for the button
#     button_style = """
#     <style>
#     .stButton>button {
#         background-color: #4CAF50; /* Green background color */
#         color: white; /* White text color */
#     .stButton>button:hover {
#         background-color: #45a049; /* Darker green color on hover */
#     }
#     style>
#     """

#     # Display the custom CSS style
#     st.markdown(button_style, unsafe_allow_html=True)
#     st.write("Click the SPEAK and speak your question:")
    
#     language_mapping = {
#         'English': 'en-US-JennyNeural',
#         'Filipino': 'en-PH-RosaNeural',
#         'Hindi': 'en-IN-NeerjaNeural',
#         'Spanish': 'es-CL-CatalinaNeural',
#         'French': 'fr-CH-ArianeNeural',
#         'German': 'de-DE-KatjaNeural',
#         'Italian': 'it-IT-ElsaNeural',
#         'Japanese': 'ja-JP-KeitaNeural',
#         'Chinese': 'wuu-CN-XiaotongNeural'}
#     # Create a SelectBox to display language names

#     language_mapping_input = {
#         'English': 'en',
#         'Filipino': 'tl',
#         'Hindi' : 'hi',
#         'Spanish': 'es',
#         'French': 'fr',
#         'German': 'de',
#         'Italian': 'it',
#         'Japanese': 'ja',
#         'Chinese': 'zh',}
    
#     col1, col2 = st.columns(2)
#     with col1:
#         selected_language_name = st.selectbox('Select a Language Accent for I/P', list(language_mapping_input.keys()), key='3')
#         selected_language_input = language_mapping_input.get(selected_language_name)

#     with col2:
#         selected_language_name_out = st.selectbox('Select a Language Accent for O/P', list(language_mapping.keys()), key='4')
#         selected_language_code = language_mapping.get(selected_language_name_out)
    
#     FILE_PATH = 'Bot_folder/' + st.session_state.Bot_name + "/"+ selected_language_name +"_memory.pkl"
    
#     # Check if the file exists
#     if not os.path.exists(FILE_PATH):
#         # Create the file
#         empty_data = 'None'
#         with open(FILE_PATH, "wb") as file:
#             # Write initial content to the file if needed
#             pickle.dump(empty_data,file)
      
#     conversation = []
#     query = "None"
#     but = st.button("SPEAK")
  
#     # output = "Welcome to Speakingbot"
#     if but:
#         query = recognize_speech(selected_language_input)
#         if query is not None and query.strip():
#             st.markdown(f"**Query:**")
#             st.write(f"{query}")

#     if query != "None":
#         # selected_language_name = st.selectbox('Select a Speech language', list(language_mapping.keys()), key='3')
#         # selected_language_code = language_mapping.get(selected_language_name)
#         conversation.append(("User", query))
#         if query.lower() in ["hi", "hello", "hey", "hi.", "hello.", "hey."]:
#             output = "Hello! How can I help you?"
#         else:
#             output, memory_pass = generate_response(query, vectordb, FILE_PATH, OPENAI_API_KEY)
#             with open(FILE_PATH,'wb') as f:
#                 pickle.dump(memory_pass,f)

#         conversation.append(("ChatBot", output))
            
#         st.markdown(f"**Output:**")
#         st.write(f"{output}")
#             #text_to_speech(output)
        
#         #tts = gTTS(text=output, lang=selected_language_code, slow=False)
#             # Save the generated speech as an audio file (you can also use a temporary file)
#         #tts.save(mp3_path)
#         #with open(mp3_path, 'rb') as audio_file:
#         #    audio_bytes = audio_file.read()
#         #st.audio(audio_bytes, format="audio/mp3")

#         speech_config.speech_synthesis_voice_name=selected_language_code #'en-US-JennyNeural'
#         speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)
        
#         speech_synthesis_result = speech_synthesizer.speak_text_async(output).get()

            
            
                
# if __name__ == '__main__':
#     main()


# import streamlit as st
# import os
# import openai
# import pickle
# import speech_recognition as sr
# import azure.cognitiveservices.speech as speechsdk
# from dotenv import load_dotenv
# from langchain.embeddings.openai import OpenAIEmbeddings
# from langchain.text_splitter import CharacterTextSplitter
# from langchain.chains import ConversationalRetrievalChain
# from langchain.memory import ConversationBufferMemory
# from langchain.chat_models import ChatOpenAI
# from langchain.vectorstores import FAISS
# import time

# # Load environment variables
# load_dotenv()

# # Initialize session state if needed
# if 'Bot_name' not in st.session_state:
#     st.error("Bot name not set. Please go back to the main page.")
#     from streamlit_extras.switch_page_button import switch_page
#     if st.button("Return to main page"):
#         switch_page("main")
#     st.stop()

# # Get API keys from environment variables or use fallbacks
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY",  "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")
# SPEECH_KEY = os.getenv("AZURE_SPEECH_KEY", "21914438a7bd4a64a100c80350775b70" )
# SPEECH_REGION = os.getenv("AZURE_SPEECH_REGION", "centralus")

# # Configure Azure Speech SDK
# try:
#     speech_config = speechsdk.SpeechConfig(subscription=SPEECH_KEY, region=SPEECH_REGION)
#     audio_config = speechsdk.audio.AudioOutputConfig(use_default_speaker=True)
# except Exception as e:
#     st.warning(f"Azure Speech configuration warning: {e}")
#     st.warning("Text-to-speech functionality may not work properly.")

# # Constants
# embedding_file = f'Bot_folder/{st.session_state.Bot_name}/embedding.pkl'
# mp3_path = f'Bot_folder/{st.session_state.Bot_name}/output.mp3'

# def load_memory(file_path):
#     try:
#         if not os.path.exists(file_path):
#             with open(file_path, "wb") as file:
#                 pickle.dump('None', file)
                
#         with open(file_path, "rb") as file:
#             memory_data = pickle.load(file)
            
#         if memory_data == 'None':
#             return None
#         return memory_data
#     except Exception as e:
#         st.error(f"Error loading memory: {e}")
#         return None

# def save_memory(memory, file_path):
#     try:
#         os.makedirs(os.path.dirname(file_path), exist_ok=True)
#         with open(file_path, 'wb') as f:
#             pickle.dump(memory, f)
#         return True
#     except Exception as e:
#         st.error(f"Error saving memory: {e}")
#         return False

# def whisper(audio, selected_language_input):
#     try:
#         # Set OpenAI API key
#         openai.api_key = OPENAI_API_KEY
        
#         # Save audio to a WAV file
#         with open('speech.wav', 'wb') as f:
#             f.write(audio.get_wav_data())
            
#         # Open the WAV file for processing
#         speech_file = open('speech.wav', 'rb')
        
#         # Use OpenAI's Whisper model for transcription
#         completion = openai.Audio.transcribe(
#             model="whisper-1",
#             file=speech_file,
#             language=selected_language_input
#         )
        
#         # Extract and return the transcribed text
#         return completion.text
#     except Exception as e:
#         st.error(f"Error in speech recognition: {e}")
#         return None

# def recognize_speech(selected_language_input):
#     try:
#         r = sr.Recognizer()
#         mic = sr.Microphone(device_index=0)
#         r.dynamic_energy_threshold = False
#         r.energy_threshold = 150  # 300 is the default value of the SR library

#         with mic as source:
#             st.write("Speak something...")
#             audio = r.listen(source, timeout=5, phrase_time_limit=10)
#             st.write("Done listening.")
            
#         # Use Whisper for speech recognition
#         query = whisper(audio, selected_language_input)
#         return query
#     except sr.WaitTimeoutError:
#         st.warning("No speech detected. Please try again.")
#         return None
#     except sr.UnknownValueError:
#         st.warning("Sorry, I could not understand what you said.")
#         return None
#     except sr.RequestError as e:
#         st.error(f"Speech recognition error: {e}")
#         return None
#     except Exception as e:
#         st.error(f"Unexpected error: {e}")
#         return None

# def text_to_speech_azure(text, voice_name):
#     try:
#         # Configure the voice
#         speech_config.speech_synthesis_voice_name = voice_name
        
#         # Create a speech synthesizer
#         speech_synthesizer = speechsdk.SpeechSynthesizer(
#             speech_config=speech_config, 
#             audio_config=audio_config
#         )
        
#         # Synthesize the text to speech
#         result = speech_synthesizer.speak_text_async(text).get()
        
#         # Check for errors
#         if result.reason == speechsdk.ResultReason.Canceled:
#             cancellation_details = result.cancellation_details
#             st.error(f"Speech synthesis canceled: {cancellation_details.reason}")
#             st.error(f"Error details: {cancellation_details.error_details}")
#             return False
            
#         return True
#     except Exception as e:
#         st.error(f"Error in text-to-speech: {e}")
#         return False

# def generate_response(prompt, vectordb, file_path, openai_api_key):
#     try:
#         # Set up memory for conversation
#         memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
#         contents = load_memory(file_path)
        
#         # Configure the language model
#         llm = ChatOpenAI(
#             temperature=0.7, 
#             model_name='gpt-3.5-turbo',
#             openai_api_key=openai_api_key
#         )
        
#         # Set up the retriever
#         retriever = vectordb.as_retriever(search_kwargs={"k": 4})
        
#         # Create a conversational chain
#         if contents is None or contents == 'None':
#             # New conversation
#             chain = ConversationalRetrievalChain.from_llm(
#                 llm=llm,
#                 retriever=retriever,
#                 memory=memory,
#                 verbose=False
#             )
#         else:
#             # Continue existing conversation
#             memory = contents
#             chain = ConversationalRetrievalChain.from_llm(
#                 llm=llm,
#                 retriever=retriever,
#                 memory=memory,
#                 verbose=False
#             )
        
#         # Generate response
#         result = chain({"question": prompt})
#         return result['answer'], memory
#     except Exception as e:
#         st.error(f"Error generating response: {e}")
#         return f"I'm sorry, I encountered an error: {str(e)}", memory

# def main():
#     # Set OpenAI API key
#     os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY
#     openai.api_key = OPENAI_API_KEY

#     # Load embeddings
#     try:
#         with open(embedding_file, "rb") as f:
#             vectordb = pickle.load(f)
#     except FileNotFoundError:
#         st.error(f"Embedding file not found: {embedding_file}")
#         st.error("Please go back and create embeddings first.")
#         from streamlit_extras.switch_page_button import switch_page
#         if st.button("Return to main page"):
#             switch_page("main")
#         st.stop()
#     except Exception as e:
#         st.error(f"Error loading embeddings: {e}")
#         st.error("Please go back and recreate your bot.")
#         from streamlit_extras.switch_page_button import switch_page
#         if st.button("Return to main page"):
#             switch_page("main")
#         st.stop()

#     # Display bot header
#     with st.chat_message("user"):
#         st.write("**Custom Speaking Bot** 👋")
    
#     # Define CSS style for button
#     st.markdown("""
#     <style>
#     .stButton>button {
#         background-color: #4CAF50;
#         color: white;
#     }
#     .stButton>button:hover {
#         background-color: #45a049;
#     }
#     </style>
#     """, unsafe_allow_html=True)
    
#     st.write("Click the SPEAK button and speak your question:")
    
#     # Language mapping for text-to-speech voices
#     language_mapping = {
#         'English': 'en-US-JennyNeural',
#         'Filipino': 'en-PH-RosaNeural',
#         'Hindi': 'en-IN-NeerjaNeural',
#         'Spanish': 'es-CL-CatalinaNeural',
#         'French': 'fr-CH-ArianeNeural',
#         'German': 'de-DE-KatjaNeural',
#         'Italian': 'it-IT-ElsaNeural',
#         'Japanese': 'ja-JP-KeitaNeural',
#         'Chinese': 'wuu-CN-XiaotongNeural'
#     }
    
#     # Language mapping for speech recognition
#     language_mapping_input = {
#         'English': 'en',
#         'Filipino': 'tl',
#         'Hindi': 'hi',
#         'Spanish': 'es',
#         'French': 'fr',
#         'German': 'de',
#         'Italian': 'it',
#         'Japanese': 'ja',
#         'Chinese': 'zh',
#     }
    
#     # Language selection
#     col1, col2 = st.columns(2)
#     with col1:
#         selected_language_name = st.selectbox(
#             'Select a Language for Input', 
#             list(language_mapping_input.keys()), 
#             key='3'
#         )
#         selected_language_input = language_mapping_input.get(selected_language_name)

#     with col2:
#         selected_language_name_out = st.selectbox(
#             'Select a Language for Output', 
#             list(language_mapping.keys()), 
#             key='4'
#         )
#         selected_language_code = language_mapping.get(selected_language_name_out)
    
#     # Set up memory file path based on selected language
#     file_path = f'Bot_folder/{st.session_state.Bot_name}/{selected_language_name}_memory.pkl'
    
#     # Initialize conversation and query
#     conversation = []
#     query = "None"
    
#     # Speech recognition button
#     but = st.button("SPEAK")
#     if but:
#         query = recognize_speech(selected_language_input)
#         if query is not None and query.strip():
#             st.markdown(f"**Query:**")
#             st.write(f"{query}")

#     # Process query and generate response
#     if query != "None" and query is not None:
#         conversation.append(("User", query))
        
#         # Handle greetings separately
#         if query.lower() in ["hi", "hello", "hey", "hi.", "hello.", "hey."]:
#             output = "Hello! How can I help you?"
#         else:
#             # Generate response using LangChain
#             with st.spinner('Thinking...'):
#                 output, memory_pass = generate_response(query, vectordb, file_path, OPENAI_API_KEY)
#                 save_memory(memory_pass, file_path)

#         conversation.append(("ChatBot", output))
        
#         # Display the output
#         st.markdown(f"**Output:**")
#         st.write(f"{output}")
        
#         # Convert response to speech
#         with st.spinner('Converting to speech...'):
#             success = text_to_speech_azure(output, selected_language_code)
#             if not success:
#                 st.warning("Text-to-speech failed. Please check your Azure Speech Service configuration.")
                
# if __name__ == '__main__':
#     main()


import streamlit as st
import os
import openai
import pickle
import speech_recognition as sr
import pyttsx3
from gtts import gTTS
import tempfile
from pygame import mixer
import time
from dotenv import load_dotenv
from langchain.embeddings.openai import OpenAIEmbeddings
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.chat_models import ChatOpenAI
from langchain.vectorstores import FAISS

# Load environment variables
load_dotenv()

# Initialize session state if needed
if 'Bot_name' not in st.session_state:
    st.error("Bot name not set. Please go back to the main page.")
    from streamlit_extras.switch_page_button import switch_page
    if st.button("Return to main page"):
        switch_page("main")
    st.stop()

# Get API key from environment variable or use fallback
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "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")

# Constants
embedding_file = f'Bot_folder/{st.session_state.Bot_name}/embedding.pkl'
audio_path = f'Bot_folder/{st.session_state.Bot_name}/output.mp3'

# Initialize pygame mixer for audio playback
try:
    mixer.init()
except Exception as e:
    st.warning(f"Audio playback initialization warning: {e}")
    st.warning("Audio playback may not work properly.")

def load_memory(file_path):
    try:
        if not os.path.exists(file_path):
            with open(file_path, "wb") as file:
                pickle.dump('None', file)
                
        with open(file_path, "rb") as file:
            memory_data = pickle.load(file)
            
        if memory_data == 'None':
            return None
        return memory_data
    except Exception as e:
        st.error(f"Error loading memory: {e}")
        return None

def save_memory(memory, file_path):
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'wb') as f:
            pickle.dump(memory, f)
        return True
    except Exception as e:
        st.error(f"Error saving memory: {e}")
        return False

def whisper(audio, selected_language_input):
    try:
        # Set OpenAI API key
        openai.api_key = OPENAI_API_KEY
        
        # Save audio to a WAV file
        with open('speech.wav', 'wb') as f:
            f.write(audio.get_wav_data())
            
        # Open the WAV file for processing
        speech_file = open('speech.wav', 'rb')
        
        # Use OpenAI's Whisper model for transcription
        completion = openai.Audio.transcribe(
            model="whisper-1",
            file=speech_file,
            language=selected_language_input
        )
        
        # Extract and return the transcribed text
        return completion.text
    except Exception as e:
        st.error(f"Error in speech recognition: {e}")
        return None

def recognize_speech(selected_language_input):
    try:
        r = sr.Recognizer()
        mic = sr.Microphone(device_index=0)
        r.dynamic_energy_threshold = False
        r.energy_threshold = 150  # 300 is the default value of the SR library

        with mic as source:
            st.write("Speak something...")
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            st.write("Done listening.")
            
        # Use Whisper for speech recognition
        query = whisper(audio, selected_language_input)
        return query
    except sr.WaitTimeoutError:
        st.warning("No speech detected. Please try again.")
        return None
    except sr.UnknownValueError:
        st.warning("Sorry, I could not understand what you said.")
        return None
    except sr.RequestError as e:
        st.error(f"Speech recognition error: {e}")
        return None
    except Exception as e:
        st.error(f"Unexpected error: {e}")
        return None

def text_to_speech_gtts(text, lang_code):
    """Use Google's Text-to-Speech API to convert text to speech"""
    try:
        # Ensure the directory exists
        os.makedirs(os.path.dirname(audio_path), exist_ok=True)
        
        # Convert text to speech using gTTS
        tts = gTTS(text=text, lang=lang_code, slow=False)
        
        # Save to a temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
        temp_filename = temp_file.name
        temp_file.close()
        
        # Save the audio
        tts.save(temp_filename)
        
        # Play the audio using pygame
        mixer.music.load(temp_filename)
        mixer.music.play()
        
        # Wait for playback to finish
        while mixer.music.get_busy():
            time.sleep(0.1)
            
        # Clean up
        mixer.music.unload()
        os.unlink(temp_filename)
        return True
    except Exception as e:
        st.warning(f"Google TTS failed: {e}. Trying fallback...")
        return False

def text_to_speech_pyttsx3(text):
    """Use pyttsx3 for offline text-to-speech as a fallback"""
    try:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        return True
    except Exception as e:
        st.error(f"Fallback TTS failed: {e}")
        return False

def text_to_speech(text, lang_code):
    """Attempt text-to-speech with gTTS first, fall back to pyttsx3 if needed"""
    # Try Google TTS first (better quality but requires internet)
    success = text_to_speech_gtts(text, lang_code)
    
    # If Google TTS fails, use pyttsx3 as fallback
    if not success:
        return text_to_speech_pyttsx3(text)
    
    return success

def generate_response(prompt, vectordb, file_path, openai_api_key):
    try:
        # Set up memory for conversation
        memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
        contents = load_memory(file_path)
        
        # Configure the language model
        llm = ChatOpenAI(
            temperature=0.7, 
            model_name='gpt-3.5-turbo',
            openai_api_key=openai_api_key
        )
        
        # Set up the retriever
        retriever = vectordb.as_retriever(search_kwargs={"k": 4})
        
        # Create a conversational chain
        if contents is None or contents == 'None':
            # New conversation
            chain = ConversationalRetrievalChain.from_llm(
                llm=llm,
                retriever=retriever,
                memory=memory,
                verbose=False
            )
        else:
            # Continue existing conversation
            memory = contents
            chain = ConversationalRetrievalChain.from_llm(
                llm=llm,
                retriever=retriever,
                memory=memory,
                verbose=False
            )
        
        # Generate response
        result = chain({"question": prompt})
        return result['answer'], memory
    except Exception as e:
        st.error(f"Error generating response: {e}")
        return f"I'm sorry, I encountered an error: {str(e)}", memory

def main():
    # Set OpenAI API key
    os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY
    openai.api_key = OPENAI_API_KEY

    # Load embeddings
    try:
        with open(embedding_file, "rb") as f:
            vectordb = pickle.load(f)
    except FileNotFoundError:
        st.error(f"Embedding file not found: {embedding_file}")
        st.error("Please go back and create embeddings first.")
        from streamlit_extras.switch_page_button import switch_page
        if st.button("Return to main page"):
            switch_page("main")
        st.stop()
    except Exception as e:
        st.error(f"Error loading embeddings: {e}")
        st.error("Please go back and recreate your bot.")
        from streamlit_extras.switch_page_button import switch_page
        if st.button("Return to main page"):
            switch_page("main")
        st.stop()

    # Display bot header
    with st.chat_message("user"):
        st.write("**Custom Speaking Bot** 👋")
    
    # Define CSS style for button
    st.markdown("""
    <style>
    .stButton>button {
        background-color: #4CAF50;
        color: white;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.write("Click the SPEAK button and speak your question:")
    
    # Language mapping for Google TTS (more limited than Azure)
    language_mapping = {
        'English': 'en',
        'Filipino': 'tl',
        'Hindi': 'hi',
        'Spanish': 'es',
        'French': 'fr',
        'German': 'de',
        'Italian': 'it',
        'Japanese': 'ja',
        'Chinese': 'zh-CN',
    }
    
    # Language mapping for speech recognition
    language_mapping_input = {
        'English': 'en',
        'Filipino': 'tl',
        'Hindi': 'hi',
        'Spanish': 'es',
        'French': 'fr',
        'German': 'de',
        'Italian': 'it',
        'Japanese': 'ja',
        'Chinese': 'zh',
    }
    
    # Language selection
    col1, col2 = st.columns(2)
    with col1:
        selected_language_name = st.selectbox(
            'Select a Language for Input', 
            list(language_mapping_input.keys()), 
            key='3'
        )
        selected_language_input = language_mapping_input.get(selected_language_name)

    with col2:
        selected_language_name_out = st.selectbox(
            'Select a Language for Output', 
            list(language_mapping.keys()), 
            key='4'
        )
        selected_language_code = language_mapping.get(selected_language_name_out)
    
    # Set up memory file path based on selected language
    file_path = f'Bot_folder/{st.session_state.Bot_name}/{selected_language_name}_memory.pkl'
    
    # Initialize conversation and query
    conversation = []
    query = "None"
    
    # Speech recognition button
    but = st.button("SPEAK")
    if but:
        query = recognize_speech(selected_language_input)
        if query is not None and query.strip():
            st.markdown(f"**Query:**")
            st.write(f"{query}")

    # Process query and generate response
    if query != "None" and query is not None:
        conversation.append(("User", query))
        
        # Handle greetings separately
        if query.lower() in ["hi", "hello", "hey", "hi.", "hello.", "hey."]:
            output = "Hello! How can I help you?"
        else:
            # Generate response using LangChain
            with st.spinner('Thinking...'):
                output, memory_pass = generate_response(query, vectordb, file_path, OPENAI_API_KEY)
                save_memory(memory_pass, file_path)

        conversation.append(("ChatBot", output))
        
        # Display the output
        st.markdown(f"**Output:**")
        st.write(f"{output}")
        
        # Convert response to speech
        with st.spinner('Converting to speech...'):
            success = text_to_speech(output, selected_language_code)
            if not success:
                st.warning("Text-to-speech failed with both gTTS and pyttsx3.")
                
if __name__ == '__main__':
    main()