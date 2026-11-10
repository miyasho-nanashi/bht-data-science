
from sentence_transformers    import SentenceTransformer
from pinecone                 import Pinecone #, ServerlessSpec

import core.HelperTools       as ht

# -----------------------------------------------------------------------------
@ht.timer
def load_pinecone_with_model_and_index(pdict, input_type, PINECONE_API_KEY):
    """_"""
    
    pinecone        = Pinecone(api_key=PINECONE_API_KEY)
    
    if input_type == 'pdf':
        INDEX_NAME1      =    pdict['vecdb_index_pdf2']     
    elif input_type == 'csv':
        INDEX_NAME1      =    pdict['vecdb_index_csv2']     

    vecdb_index     = pinecone.Index(INDEX_NAME1)
    vecdb_index.describe_index_stats()
    
    model_vecdb     = SentenceTransformer(pdict['sentence_encoder'] )
    
    return model_vecdb, vecdb_index

# -----------------------------------------------------------------------------
@ht.timer 
def use_anthropic_chat_stream(pdict, anthropic_client, system_role_definition, user_query_complete): 
    """Anthropic - Stream"""
    
    anthropic_message               = [
        # {"role": "system",
        #  "content": system_role_definition
        #     },
        {"role": "user",
         "content": user_query_complete
            }
    ]
    
    stream_result = ""
    with anthropic_client.messages.stream(
            max_tokens  = 1024,
            messages    = anthropic_message,
            model       = pdict['LLM'],
    ) as stream:
        for text in stream.text_stream:
            stream_result += text
            print(text, end="", flush=True)
    
# -----------------------------------------------------------------------------
@ht.timer 
def use_openai_chat_stream(pdict, openai_client, system_role_definition, user_query_complete): 
    """OpenAI - Stream"""
    
    openai_message               = [
        # {"role": "system",
        #  "content": system_role_definition
        #     },
        {"role": "user",
         "content": user_query_complete
            }
    ]
    
    stream = openai_client.chat.completions.create(
        model           = pdict['LLM'],
        messages        = openai_message,
        stream=True,
    )
    
    ret_string = ""
    
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            delta_output = chunk.choices[0].delta.content
            
            print(delta_output, end="")
            
            ret_string += delta_output
            
    return ret_string





