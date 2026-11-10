
import sys
print(sys.executable)


# -----------------------------------------------------------------------------
# DevEnv:
    
currentWorkingDirectory = os.path.dirname(os.path.abspath(__file__))
# currentWorkingDirectory = "/Users/haraldstein/Desktop/Eigenes/University of Europe for Applied Sciences/Machine Learning _SS2026/tutorial_env_chapter_09"

# Docker:
# currentWorkingDirectory = "/app"
# -----------------------------------------------------------------------------
# import pandas as pd
import os
os.chdir(currentWorkingDirectory)
print("Current working directory\n" + os.getcwd())
# -----------------------------------------------------------------------------

from core.DLAIUtils           import Utils
import core.HelperTools       as ht
from config                   import pdict

# from llama_index.core import VectorStoreIndex, SimpleDirectoryReader 
# from llama_parse import LlamaParse
# from llama_index.readers.confluence import ConfluenceReader

# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

import csv


pdf_file        = 'The Eternal Empire A Comprehensive History of Ancient Egypt.pdf'

# utils                   = Utils()
# LLAMA_CLOUD_KEY = utils.get_llamaindex_api_key()
# parser          = LlamaParse(api_key = LLAMA_CLOUD_KEY, result_type = "markdown")


def process_pdf(file_path):
    # create a loader
    loader = PyPDFLoader(file_path)
    # load your data
    data = loader.load()
    # Split your data up into smaller documents with Chunks
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    documents = text_splitter.split_documents(data)
    # Convert Document objects into strings
    texts = [str(doc) for doc in documents]
    return texts





# -----------------------------------------------------------------------------
@ht.timer
def main():
    
    texts       = process_pdf(pdf_file) 
    
    ht.pickle_out(texts, pdict['chunks_from_pdf_1'])
    
    # with open(pdict['chunks_from_pdf_1'], 'w', newline='', encoding="utf-8") as file:
    #     writer = csv.writer(file)
    #     for item in texts:
    #         writer.writerow([item])  # Writing each item in its own row
    



if __name__ == "__main__":
    main()        
    
