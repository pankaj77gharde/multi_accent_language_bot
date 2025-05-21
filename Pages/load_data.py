# import os
# import shutil
# import warnings
# import pandas as pd
# import streamlit as st
# import numpy as np
# from streamlit_extras.switch_page_button import switch_page
# import requests
# from bs4 import BeautifulSoup
# from dotenv import load_dotenv, find_dotenv
# from langchain.document_loaders import UnstructuredURLLoader
# from langchain.text_splitter import CharacterTextSplitter
# import pickle
# import faiss
# from langchain.vectorstores import FAISS
# from langchain.embeddings import OpenAIEmbeddings
# import ast

# OPENAI_API_KEY = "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"

# warnings.warn('ignore', category=FutureWarning)
# np.random.seed(1)
# warnings.simplefilter("ignore")

# ALLOWED_EXTENSIONS = (['xml'])

# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urlparse, urljoin
# import re

# # Function to check if a list item contains a URL
# def contains_url(item):
#     url_pattern = r'https?://\S+'
#     return re.search(url_pattern, item) is not None

# # Function to get all the unique URLs from a webpage
# def get_unique_urls(base_url):
#     # Initialize a set to store the unique URLs
#     unique_urls = set()
    
#     unique_urls.add(base_url)
#     # Send an HTTP GET request to the base_url
#     response = requests.get(base_url)
    
#     # Check if the request was successful (status code 200)
#     if response.status_code == 200:
#         # Parse the HTML content of the page using BeautifulSoup
#         soup = BeautifulSoup(response.text, 'html.parser')
        
#         # Find all anchor tags (a) with href attributes
#         for anchor in soup.find_all('a', href=True):
#             # Get the href attribute value
#             href = anchor['href']
            
#             # Join the URL with the base_url to handle relative URLs
#             full_url = urljoin(base_url, href)
            
#             # Add the full URL to the set (duplicates will be automatically removed)
#             unique_urls.add(full_url)
    
#     # Filter the list to get URLs
#     url_list = [item for item in unique_urls if contains_url(item)]
#     # Convert the set back to a list
#     return list(url_list)
    

# def parse_sitemap(url):
#     response = requests.get(url)
#     soup = BeautifulSoup(response.content, "xml")
#     urls = [element.text for element in soup.find_all("loc")]
#     return urls
    
# def allowed_file(filename):
#     return '.' in filename and \
#         filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
        
# def find_vector_emb(sites, Bot_folder):

#     print("save file: ",  str(Bot_folder + "embedding.pkl"))
#     sites_filtered = [url for url in sites if '/reference/' not in url and '?hl' not in url]
#     print(len(sites_filtered))
    
#     loaders = UnstructuredURLLoader(urls=sites_filtered)
#     data = loaders.load()
    
#     text_splitter = CharacterTextSplitter(separator='\n', 
#                                       chunk_size=1000, 
#                                       chunk_overlap=200)
                              
#     docs = text_splitter.split_documents(data)
    
#     embeddings = OpenAIEmbeddings()
#     vectorStore_openAI = FAISS.from_documents(docs, embeddings)
    
#     #save embedding 
#     with open(str(Bot_folder + "embedding.pkl"), "wb") as f:
#         pickle.dump(vectorStore_openAI, f)
    


# with st.chat_message("user"):
#     st.write("**Custom Speaking Bot** 👋")

# os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY


# if st.session_state.sitemap == "True":
#     file = st.session_state.file_name
#     if file:
#         UPLOAD_FOLDER = 'Bot_folder/' + st.session_state.Bot_name + '/' 
    
#         if file and allowed_file(file):
#             print("*******************************", file)
#             if not os.path.isdir(UPLOAD_FOLDER):
#                 os.mkdir(UPLOAD_FOLDER)
#             st.session_state.file_name = file
#             #with st.spinner('Wait for it...'):
#             sites = parse_sitemap(file)
#             find_vector_emb(sites, UPLOAD_FOLDER)
#             st.success('Done!')

#             switch_page("speaking_bot")
#         else:
#             st.subheader(':red[Unsupported xml Format] :sunglasses:')
# else:
    
#     input_str = st.session_state.web_list
#     web_list = get_unique_urls(input_str)
#     print(web_list, type(web_list))
    
#     if isinstance(web_list, list):
#         UPLOAD_FOLDER = 'Bot_folder/' + st.session_state.Bot_name + '/' 

#         if not os.path.isdir(UPLOAD_FOLDER):
#             os.mkdir(UPLOAD_FOLDER)

#         #with st.spinner('Wait for it...'):
#         find_vector_emb(web_list, UPLOAD_FOLDER)
#         st.success('Done!')

#         switch_page("speaking_bot")
#     else:
#         st.subheader(':red[Incorrect list Format] :sunglasses:')  


# import os
# import shutil
# import warnings
# import pandas as pd
# import streamlit as st
# import numpy as np
# from streamlit_extras.switch_page_button import switch_page
# import requests
# from bs4 import BeautifulSoup
# from dotenv import load_dotenv
# from langchain.document_loaders import UnstructuredURLLoader
# from langchain.text_splitter import CharacterTextSplitter
# import pickle
# import faiss
# from langchain.vectorstores import FAISS
# from langchain.embeddings import OpenAIEmbeddings
# import re
# import time

# # Load environment variables
# load_dotenv()

# # Configure warnings
# warnings.filterwarnings('ignore', category=FutureWarning)
# np.random.seed(1)
# warnings.simplefilter("ignore")

# # Get API key from environment variable or use as fallback
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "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")

# # Initialize session state if needed
# if 'Bot_name' not in st.session_state:
#     st.error("Bot name not set. Please go back to the main page.")
#     if st.button("Return to main page"):
#         switch_page("main")
#     st.stop()

# ALLOWED_EXTENSIONS = ['xml']

# # Function to check if a list item contains a URL
# def contains_url(item):
#     url_pattern = r'https?://\S+'
#     return re.search(url_pattern, item) is not None

# # Function to get all the unique URLs from a webpage
# def get_unique_urls(base_url):
#     # Initialize a set to store the unique URLs
#     unique_urls = set()
    
#     unique_urls.add(base_url)
#     # Send an HTTP GET request to the base_url
#     try:
#         response = requests.get(base_url, timeout=10)
#         response.raise_for_status()  # Raise exception for HTTP errors
        
#         # Parse the HTML content of the page using BeautifulSoup
#         soup = BeautifulSoup(response.text, 'html.parser')
        
#         # Find all anchor tags (a) with href attributes
#         for anchor in soup.find_all('a', href=True):
#             # Get the href attribute value
#             href = anchor['href']
            
#             # Join the URL with the base_url to handle relative URLs
#             full_url = requests.compat.urljoin(base_url, href)
            
#             # Add the full URL to the set (duplicates will be automatically removed)
#             unique_urls.add(full_url)
#     except requests.exceptions.RequestException as e:
#         st.error(f"Error fetching {base_url}: {e}")
    
#     # Filter the list to get URLs
#     url_list = [item for item in unique_urls if contains_url(item)]
#     # Convert the set back to a list
#     return list(url_list)
    
# def parse_sitemap(url):
#     try:
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()  # Raise exception for HTTP errors
#         soup = BeautifulSoup(response.content, "xml")
#         urls = [element.text for element in soup.find_all("loc")]
#         return urls
#     except requests.exceptions.RequestException as e:
#         st.error(f"Error parsing sitemap {url}: {e}")
#         return []
    
# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
        
# def find_vector_emb(sites, Bot_folder):
#     # Progress indicator
#     progress_bar = st.progress(0)
#     status_text = st.empty()
    
#     embedding_file = str(Bot_folder + "embedding.pkl")
#     status_text.text(f"Processing {len(sites)} URLs to create embeddings...")
    
#     # Filter out URLs that might cause issues
#     sites_filtered = [url for url in sites if '/reference/' not in url and '?hl' not in url]
#     if len(sites_filtered) == 0:
#         st.error("No valid URLs to process after filtering")
#         return False
    
#     status_text.text(f"Processing {len(sites_filtered)} URLs...")
    
#     try:
#         # Load URLs with error handling
#         loaders = UnstructuredURLLoader(urls=sites_filtered)
#         with st.spinner("Loading content from URLs..."):
#             try:
#                 data = loaders.load()
#                 if not data:
#                     st.error("No data loaded from URLs")
#                     return False
#             except Exception as e:
#                 st.error(f"Error loading content: {e}")
#                 return False
        
#         progress_bar.progress(0.3)
#         status_text.text("Splitting text into chunks...")
        
#         # Create text chunks
#         text_splitter = CharacterTextSplitter(
#             separator='\n', 
#             chunk_size=1000, 
#             chunk_overlap=200
#         )
                          
#         docs = text_splitter.split_documents(data)
#         if not docs:
#             st.error("No document chunks created")
#             return False
        
#         progress_bar.progress(0.6)
#         status_text.text("Creating embeddings... (this may take a while)")
        
#         # Create embeddings
#         try:
#             embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
#             vectorStore_openAI = FAISS.from_documents(docs, embeddings)
#         except Exception as e:
#             st.error(f"Error creating embeddings: {e}")
#             return False
        
#         progress_bar.progress(0.9)
#         status_text.text("Saving embeddings...")
        
#         # Save embedding
#         try:
#             os.makedirs(os.path.dirname(embedding_file), exist_ok=True)
#             with open(embedding_file, "wb") as f:
#                 pickle.dump(vectorStore_openAI, f)
            
#             # Create memory files for different languages
#             for lang in ["English", "Hindi", "Spanish", "French", "Filipino", "German", "Italian", "Japanese", "Chinese"]:
#                 memory_file = f"{Bot_folder}{lang}_memory.pkl"
#                 with open(memory_file, "wb") as f:
#                     pickle.dump('None', f)
                    
#             progress_bar.progress(1.0)
#             status_text.text("Embeddings created and saved successfully!")
#             return True
#         except Exception as e:
#             st.error(f"Error saving embeddings: {e}")
#             return False
            
#     except Exception as e:
#         st.error(f"Unexpected error: {e}")
#         return False

# # Main processing logic
# with st.chat_message("user"):
#     st.write("**Custom Speaking Bot** 👋")

# os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

# # Process based on sitemap or URL list
# if st.session_state.sitemap == "True":
#     file = st.session_state.file_name
#     if file:
#         UPLOAD_FOLDER = 'Bot_folder/' + st.session_state.Bot_name + '/' 
    
#         if file and allowed_file(file):
#             st.info(f"Processing sitemap: {file}")
            
#             if not os.path.isdir(UPLOAD_FOLDER):
#                 os.mkdir(UPLOAD_FOLDER)
                
#             st.session_state.file_name = file
            
#             with st.spinner('Parsing sitemap and creating embeddings...'):
#                 sites = parse_sitemap(file)
#                 if sites:
#                     success = find_vector_emb(sites, UPLOAD_FOLDER)
#                     if success:
#                         st.success('Embeddings created successfully!')
#                         time.sleep(2)  # Give user time to see success message
#                         switch_page("speaking_bot")
#                     else:
#                         st.error("Failed to create embeddings. Please check the logs.")
#                 else:
#                     st.error("No URLs found in the sitemap")
#         else:
#             st.error('Unsupported format. Please provide a valid XML sitemap URL')
# else:
#     input_str = st.session_state.web_list
#     if input_str:
#         st.info(f"Processing URL: {input_str}")
#         web_list = get_unique_urls(input_str)
        
#         if isinstance(web_list, list) and web_list:
#             UPLOAD_FOLDER = 'Bot_folder/' + st.session_state.Bot_name + '/' 

#             if not os.path.isdir(UPLOAD_FOLDER):
#                 os.mkdir(UPLOAD_FOLDER)

#             with st.spinner('Extracting URLs and creating embeddings...'):
#                 success = find_vector_emb(web_list, UPLOAD_FOLDER)
#                 if success:
#                     st.success('Embeddings created successfully!')
#                     time.sleep(2)  # Give user time to see success message
#                     switch_page("speaking_bot")
#                 else:
#                     st.error("Failed to create embeddings. Please check the logs.")
#         else:
#             st.error('No valid URLs found. Please check the provided URL')
#     else:
#         st.warning("Please enter a URL to process")



import os
import shutil
import warnings
import pandas as pd
import streamlit as st
import numpy as np
from streamlit_extras.switch_page_button import switch_page
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain.document_loaders import UnstructuredURLLoader, WebBaseLoader
from langchain.text_splitter import CharacterTextSplitter, RecursiveCharacterTextSplitter
from langchain.schema import Document
import pickle
import faiss
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
import re
import time
import traceback
from typing import List, Optional
import urllib.parse

# Load environment variables
load_dotenv()

# Configure warnings
warnings.filterwarnings('ignore', category=FutureWarning)
np.random.seed(1)
warnings.simplefilter("ignore")

# Get API key from environment variable or use as fallback
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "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")

# Initialize session state if needed
if 'Bot_name' not in st.session_state:
    st.error("Bot name not set. Please go back to the main page.")
    if st.button("Return to main page"):
        switch_page("main")
    st.stop()

ALLOWED_EXTENSIONS = ['xml']

def extract_domain(url):
    """Extract the domain from a URL."""
    parsed_url = urllib.parse.urlparse(url)
    return parsed_url.netloc

def is_valid_url(url):
    """Check if a URL is valid."""
    try:
        result = urllib.parse.urlparse(url)
        return all([result.scheme, result.netloc])
    except ValueError:
        return False

def get_unique_urls(base_url, max_urls=50):
    """Get unique URLs from a webpage with improved error handling and domain filtering."""
    unique_urls = set()
    base_domain = extract_domain(base_url)
    
    # Add the base URL to start
    if is_valid_url(base_url):
        unique_urls.add(base_url)
    else:
        st.error(f"Invalid base URL: {base_url}")
        return []
    
    # Send an HTTP GET request to the base_url
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(base_url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # Parse the HTML content of the page using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all anchor tags (a) with href attributes
        for anchor in soup.find_all('a', href=True):
            href = anchor['href']
            
            # Skip empty or javascript links
            if not href or href.startswith('javascript:') or href.startswith('#'):
                continue
            
            # Join the URL with the base_url to handle relative URLs
            full_url = requests.compat.urljoin(base_url, href)
            
            # Only add URLs from the same domain to avoid crawling the entire internet
            if extract_domain(full_url) == base_domain and is_valid_url(full_url):
                unique_urls.add(full_url)
                
            # Limit the number of URLs to process
            if len(unique_urls) >= max_urls:
                st.warning(f"Reached maximum URL limit ({max_urls}). Only processing first {max_urls} URLs.")
                break
                
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching {base_url}: {e}")
    
    return list(unique_urls)
    
def parse_sitemap(url):
    """Parse a sitemap with improved error handling and URL validation."""
    urls = []
    
    if not is_valid_url(url):
        st.error(f"Invalid sitemap URL: {url}")
        return []
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        content_type = response.headers.get('Content-Type', '')
        if 'xml' not in content_type.lower() and not url.endswith('.xml'):
            st.warning(f"The URL might not be a valid sitemap (Content-Type: {content_type})")
        
        # Try to parse as XML
        soup = BeautifulSoup(response.content, "xml")
        loc_elements = soup.find_all("loc")
        
        if not loc_elements:
            st.warning("No <loc> elements found in the sitemap.")
            # Try to find URLs in other ways
            all_urls = re.findall(r'https?://[^\s<>"\']+', response.text)
            urls.extend([url for url in all_urls if is_valid_url(url)])
        else:
            urls = [element.text for element in loc_elements if element.text and is_valid_url(element.text)]
        
        # Limit the number of URLs to process
        if len(urls) > 100:
            st.warning(f"Found {len(urls)} URLs in the sitemap. Only processing first 100 for performance.")
            urls = urls[:100]
            
        # Log the found URLs for debugging
        st.write(f"Found {len(urls)} URLs in the sitemap")
        
        return urls
    except Exception as e:
        st.error(f"Error parsing sitemap {url}: {str(e)}")
        st.error(traceback.format_exc())
        return []
    
def allowed_file(url):
    """Check if a URL is likely to be a sitemap."""
    return url.endswith('.xml') or 'sitemap' in url.lower()

def fetch_url_content(url, retry_count=2):
    """Fetch content from a URL with retries and error handling."""
    for attempt in range(retry_count + 1):
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=15)
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            if attempt < retry_count:
                st.warning(f"Retry {attempt+1}/{retry_count} for {url}: {e}")
                time.sleep(2)  # Wait before retrying
            else:
                st.error(f"Failed to fetch {url} after {retry_count} retries: {e}")
                return None

def load_url_documents(urls: List[str]) -> List[Document]:
    """Load documents from URLs with custom handling for better reliability."""
    documents = []
    for i, url in enumerate(urls):
        # Show progress
        if i % 5 == 0:
            st.write(f"Loading URL {i+1}/{len(urls)}")
            
        try:
            # Use WebBaseLoader which can be more resilient than UnstructuredURLLoader
            loader = WebBaseLoader(url)
            docs = loader.load()
            if docs:
                documents.extend(docs)
                st.write(f"✅ Loaded {len(docs)} document(s) from {url}")
            else:
                # Fallback to manual fetching if WebBaseLoader returned no documents
                content = fetch_url_content(url)
                if content:
                    # Create a simple document from the content
                    documents.append(Document(page_content=content, metadata={"source": url}))
                    st.write(f"✅ Loaded content manually from {url}")
        except Exception as e:
            st.error(f"Error loading {url}: {str(e)}")
            # Try to get at least some content
            try:
                content = fetch_url_content(url)
                if content:
                    soup = BeautifulSoup(content, 'html.parser')
                    # Extract text from paragraphs, headings, etc.
                    text_elements = [elem.get_text() for elem in soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li'])]
                    text = "\n\n".join(text_elements)
                    if text.strip():
                        documents.append(Document(page_content=text, metadata={"source": url}))
                        st.write(f"⚠️ Partially loaded content from {url}")
            except Exception as fallback_error:
                st.error(f"Fallback loading also failed for {url}: {str(fallback_error)}")
    
    return documents

def find_vector_emb(sites, Bot_folder):
    """Create vector embeddings from website content with improved handling."""
    # Progress indicator
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    embedding_file = str(Bot_folder + "embedding.pkl")
    status_text.text(f"Processing {len(sites)} URLs to create embeddings...")
    
    # Filter out URLs that might cause issues
    sites_filtered = [url for url in sites if is_valid_url(url)]
    if len(sites_filtered) == 0:
        st.error("No valid URLs to process after filtering")
        return False
    
    # Remove duplicates
    sites_filtered = list(set(sites_filtered))
    status_text.text(f"Processing {len(sites_filtered)} unique URLs...")
    
    try:
        # Load content from URLs
        with st.spinner("Loading content from URLs..."):
            documents = load_url_documents(sites_filtered)
            
            if not documents:
                st.error("No documents loaded from URLs")
                return False
                
            st.success(f"Successfully loaded {len(documents)} documents from {len(sites_filtered)} URLs")
        
        progress_bar.progress(0.4)
        status_text.text("Splitting text into chunks...")
        
        # Create text chunks using RecursiveCharacterTextSplitter for better chunking
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        docs = text_splitter.split_documents(documents)
        if not docs:
            st.error("No document chunks created")
            return False
        
        st.success(f"Created {len(docs)} document chunks")
        progress_bar.progress(0.7)
        status_text.text("Creating embeddings... (this may take a while)")
        
        # Create embeddings
        try:
            embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
            vectorStore_openAI = FAISS.from_documents(docs, embeddings)
            st.success(f"Successfully created embeddings")
        except Exception as e:
            st.error(f"Error creating embeddings: {str(e)}")
            st.error(traceback.format_exc())
            return False
        
        progress_bar.progress(0.9)
        status_text.text("Saving embeddings...")
        
        # Save embedding
        try:
            os.makedirs(os.path.dirname(embedding_file), exist_ok=True)
            with open(embedding_file, "wb") as f:
                pickle.dump(vectorStore_openAI, f)
            
            # Create memory files for different languages
            for lang in ["English", "Hindi", "Spanish", "French", "Filipino", "German", "Italian", "Japanese", "Chinese"]:
                memory_file = f"{Bot_folder}{lang}_memory.pkl"
                with open(memory_file, "wb") as f:
                    pickle.dump('None', f)
                    
            progress_bar.progress(1.0)
            status_text.text("Embeddings created and saved successfully!")
            return True
        except Exception as e:
            st.error(f"Error saving embeddings: {str(e)}")
            st.error(traceback.format_exc())
            return False
            
    except Exception as e:
        st.error(f"Unexpected error: {str(e)}")
        st.error(traceback.format_exc())
        return False

# Main UI and processing logic
st.set_page_config(page_title="Custom Speaking Bot - Load Data", layout="wide")

with st.chat_message("user"):
    st.write("**Custom Speaking Bot Data Loader** 👋")
    st.write("This page loads website content for your custom bot.")

os.environ['OPENAI_API_KEY'] = OPENAI_API_KEY

# Add debug options
with st.expander("Debug Options"):
    max_urls = st.slider("Maximum URLs to Process", 5, 200, 50)
    retry_attempts = st.slider("Retry Attempts per URL", 1, 5, 2)
    show_detailed_logs = st.checkbox("Show Detailed Logs", value=False)

# Process based on sitemap or URL list
if st.session_state.sitemap == "True":
    file = st.session_state.file_name
    
    if file:
        UPLOAD_FOLDER = 'Bot_folder/' + st.session_state.Bot_name + '/' 
    
        if allowed_file(file):
            st.info(f"Processing sitemap: {file}")
            
            if not os.path.isdir(UPLOAD_FOLDER):
                os.mkdir(UPLOAD_FOLDER)
                
            st.session_state.file_name = file
            
            # Show a loading button instead of automatic processing
            if st.button("Start Processing Sitemap"):
                with st.spinner('Parsing sitemap and creating embeddings...'):
                    sites = parse_sitemap(file)
                    if sites:
                        if show_detailed_logs:
                            st.write("First 10 URLs from sitemap:")
                            for i, url in enumerate(sites[:10]):
                                st.write(f"{i+1}. {url}")
                        
                        success = find_vector_emb(sites[:max_urls], UPLOAD_FOLDER)
                        if success:
                            st.success('Embeddings created successfully!')
                            st.balloons()
                            
                            if st.button("Continue to Speaking Bot"):
                                switch_page("speaking_bot")
                        else:
                            st.error("Failed to create embeddings. Please check the logs above.")
                    else:
                        st.error("No valid URLs found in the sitemap. Please check the URL or try a different approach.")
        else:
            st.error('The URL does not appear to be a valid sitemap. Please provide a URL ending in .xml or containing "sitemap".')
else:
    input_str = st.session_state.web_list
    
    if input_str:
        UPLOAD_FOLDER = 'Bot_folder/' + st.session_state.Bot_name + '/' 
        
        if not os.path.isdir(UPLOAD_FOLDER):
            os.mkdir(UPLOAD_FOLDER)
            
        st.info(f"Processing website: {input_str}")
        
        # Show a loading button instead of automatic processing
        if st.button("Start Processing Website"):
            with st.spinner('Extracting URLs from website...'):
                web_list = get_unique_urls(input_str, max_urls=max_urls)
                
                if len(web_list) > 0:
                    if show_detailed_logs:
                        st.write(f"Found {len(web_list)} URLs. First 10 URLs:")
                        for i, url in enumerate(web_list[:10]):
                            st.write(f"{i+1}. {url}")
                    
                    success = find_vector_emb(web_list, UPLOAD_FOLDER)
                    if success:
                        st.success('Embeddings created successfully!')
                        st.balloons()
                        
                        if st.button("Continue to Speaking Bot"):
                            switch_page("speaking_bot")
                    else:
                        st.error("Failed to create embeddings. Please check the logs above.")
                else:
                    st.error('No valid URLs found. Please check the provided URL or try a different website.')
    else:
        st.warning("Please enter a website URL to process")

# Show a direct link back to main page
if st.button("← Go Back to Main Page"):
    switch_page("main")