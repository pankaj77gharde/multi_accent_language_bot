# import os
# import shutil
# import warnings
# import pandas as pd
# import streamlit as st
# import numpy as np
# from streamlit_extras.switch_page_button import switch_page

# warnings.warn('ignore', category=FutureWarning)
# np.random.seed(1)
# warnings.simplefilter("ignore")

# OPENAI_API_KEY = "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"
# os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

# with st.chat_message("user"):
#     st.write("**Custom Speaking Bot** 👋")

# UPLOAD_FOLDER_1 = 'Bot_folder/'
# if not os.path.isdir(UPLOAD_FOLDER_1):
#     os.mkdir(UPLOAD_FOLDER_1)
# path = os.listdir('Bot_folder/')
# lis = []
# for i in range(len(path)):
#     lis.append(path[i])
# options = ["Create New Bot", "Load Existing Bot"]
# selected_index = st.radio("Select an option", options, index=0)
# if selected_index == "Create New Bot":
    
#     a, b, c = st.columns([2, .6, 2])
#     with a:
#         Bot_name = st.text_input("Enter Bot_name Name")
#         options_web_list = ["sitemap.xml link of website", "list of url"]
#         selected_index_web_list = st.radio("Select an option", options_web_list, index=0)
#         if selected_index_web_list == "sitemap.xml link of website":
#             st.session_state.file_name = st.text_input("Enter the sitemap.xml link of website")
#             st.session_state.sitemap = "True"
#         else:
#             st.session_state.web_list = st.text_input("Enter the website url")
#             print(st.session_state.web_list)
#             st.session_state.sitemap = "False"
#         User_Submit = st.button('Create Bot', key="0")
#     if User_Submit:
#         if len(Bot_name.strip()) == 0:
#             st.write("Bot Name Shouldn't be Empty! :sunglasses:" )
#         elif Bot_name not in lis:
#             st.session_state.Bot_name = Bot_name
#             os.mkdir('Bot_folder/' + Bot_name + '/')
#             switch_page("load_data")
#         else:
#             st.subheader("Bot Name Already Exist! :sunglasses:")
# else:
#     a, b, c = st.columns([2, .6, 2])
#     with a:
#         Bot_name = st.selectbox('Select the website url to load', lis, key='1')
#     st.session_state.Bot_name = Bot_name
#     with a:
#         User_Submit = st.button('Load Bot', key="0")
#     if User_Submit:
#         switch_page("speaking_bot")


import os
import shutil
import warnings
import streamlit as st
import numpy as np
from streamlit_extras.switch_page_button import switch_page
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

# Configure warnings
warnings.filterwarnings('ignore', category=FutureWarning)
np.random.seed(1)
warnings.simplefilter("ignore")

# Get API key from environment variable or use the hardcoded one as fallback
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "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")
os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

# Initialize session state variables if they don't exist
if 'Bot_name' not in st.session_state:
    st.session_state.Bot_name = ""
if 'sitemap' not in st.session_state:
    st.session_state.sitemap = "False"
if 'file_name' not in st.session_state:
    st.session_state.file_name = ""
if 'web_list' not in st.session_state:
    st.session_state.web_list = ""

with st.chat_message("user"):
    st.write("**Custom Speaking Bot** 👋")

# Create the main bot folder if it doesn't exist
UPLOAD_FOLDER_1 = 'Bot_folder/'
if not os.path.isdir(UPLOAD_FOLDER_1):
    os.mkdir(UPLOAD_FOLDER_1)

# List existing bots
try:
    path = os.listdir('Bot_folder/')
    lis = path.copy()  # Make a copy to avoid modifying during iteration
except Exception as e:
    st.error(f"Error listing bot folder: {e}")
    lis = []

# UI for creating or loading a bot
options = ["Create New Bot", "Load Existing Bot"]
selected_index = st.radio("Select an option", options, index=0)

if selected_index == "Create New Bot":
    a, b, c = st.columns([2, .6, 2])
    with a:
        Bot_name = st.text_input("Enter Bot Name")
        options_web_list = ["sitemap.xml link of website", "list of url"]
        selected_index_web_list = st.radio("Select an option", options_web_list, index=0)
        
        if selected_index_web_list == "sitemap.xml link of website":
            st.session_state.file_name = st.text_input("Enter the sitemap.xml link of website")
            st.session_state.sitemap = "True"
        else:
            st.session_state.web_list = st.text_input("Enter the website url")
            st.session_state.sitemap = "False"
            
        User_Submit = st.button('Create Bot', key="0")
        
    if User_Submit:
        if len(Bot_name.strip()) == 0:
            st.error("Bot Name Shouldn't be Empty! 😎")
        elif Bot_name not in lis:
            st.session_state.Bot_name = Bot_name
            try:
                os.mkdir('Bot_folder/' + Bot_name + '/')
                switch_page("load_data")
            except Exception as e:
                st.error(f"Error creating bot folder: {e}")
        else:
            st.error("Bot Name Already Exists! 😎")
else:
    a, b, c = st.columns([2, .6, 2])
    with a:
        if lis:
            Bot_name = st.selectbox('Select the bot to load', lis, key='1')
            st.session_state.Bot_name = Bot_name
            User_Submit = st.button('Load Bot', key="0")
            
            if User_Submit:
                switch_page("speaking_bot")
        else:
            st.warning("No bots available to load. Please create a new bot first.")
