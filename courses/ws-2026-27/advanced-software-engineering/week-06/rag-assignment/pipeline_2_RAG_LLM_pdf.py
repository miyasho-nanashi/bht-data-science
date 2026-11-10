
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

# import pandas                 as pd

# import core.module_1_GPT4asExpert    as m1 
# import core.module_2_CSV_to_Veclist  as m2_csv
# import core.module_2_PDF_to_Veclist  as m2_pdf
import core.module_3_VectorDB        as m3
import core.module_4_LLMRAG          as m4

# import core.RAG                      as rg

import core.HelperTools              as ht
from config                          import pdict

# -----------------------------------------------------------------------------
from openai                          import OpenAI
# import anthropic 

from core.DLAIUtils                  import Utils

# -----------------------------------------------------------------------------
# get api key

from dotenv import dotenv_values
values = dotenv_values(".env")
print(values)

utils = Utils()
PINECONE_API_KEY    = utils.get_pinecone_api_key()

# ANTHROPIC_API_KEY   = utils.get_anthropic_api_key()
# anthropic_client        = anthropic.Anthropic(
#     api_key = ANTHROPIC_API_KEY
#     ) 

OPENAI_API_KEY      = utils.get_openai_api_key()
openai_client           = OpenAI(
    api_key = OPENAI_API_KEY
    )

vecindname              = pdict['vecdb_index_pdf']
system_role_definition  = ""  

# -----------------------------------------------------------------------------

user_query              = 'What do you know about the Middle Kingdom ?' 
# user_query              = 'When were the pyramids built?' 
# user_query              = 'What religion did they have in old egypt?' 
# user_query              = 'What was the capital?' 

# -----------------------------------------------------------------------------
@ht.timer
def main():

    # -----------------------------------------------------------------------------
    # Load the Dataset: Chunks from PDF
    
    texts       = ht.pickle_in(pdict['chunks_from_pdf_1'])
    
    # -----------------------------------------------------------------------------
    # Check cuda and Setup the model
    model                   = m3.setup_sentence_transformer(pdict)   
    
    # Setup Pinecone
    vecdb_index             = m3.create_pinecone_index(pdict, model, vecindname)
    
    # Create Embeddings and Upsert to Pinecone
    vecdb_index1            = m3.create_embeddings_upsert_to_pinecone(pdict, model, vecdb_index, texts)
    
    vecdb_index1.describe_index_stats()
    

    # -----------------------------------------------------------------------------
    # Retrieve from VectorDB

    model_vecdb, vecdb_index    = m4.load_pinecone_with_model_and_index(pdict, 'pdf', PINECONE_API_KEY)
    
    embedding = model_vecdb.encode(user_query).tolist()
    retrieved_results = vecdb_index.query(top_k=pdict['n_results'], vector=embedding, include_metadata=True, include_values=False)
    
    print(retrieved_results)
            
    # -----------------------------------------------------------------------------
    # Use retrieved results in LLM
    
    user_query_complete         = pdict['promt_template'].format(user_query, retrieved_results)
    
    # use_anthropic_chat_stream(pdict, anthropic_client, system_role_definition, user_query_complete)
    m4.use_openai_chat_stream(pdict, openai_client, system_role_definition, user_query_complete)


if __name__ == "__main__":
    main()        
    