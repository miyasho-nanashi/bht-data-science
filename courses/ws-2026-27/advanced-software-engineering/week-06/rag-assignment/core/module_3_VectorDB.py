
import torch
from sentence_transformers    import SentenceTransformer

from tqdm.auto                import tqdm

from pinecone                 import Pinecone, ServerlessSpec
from core.DLAIUtils           import Utils

import core.HelperTools       as ht

# -----------------------------------------------------------------------------
@ht.timer
def setup_sentence_transformer(pdict):
    """_"""
    
    device                  = 'cuda' if torch.cuda.is_available() else 'cpu'
    if device != 'cuda':
        print('Sorry no cuda.')
        
    ret                     = SentenceTransformer(pdict['sentence_encoder'], device=device)
    
    return ret

# -----------------------------------------------------------------------------
@ht.timer
def create_pinecone_index(pdict, model, vecname):
    """_"""   
    
    utils                   = Utils()
    PINECONE_API_KEY        = utils.get_pinecone_api_key()
    
    pinecone                = Pinecone(api_key=PINECONE_API_KEY)
    INDEX_NAME              = utils.create_dlai_index_name(vecname)
    
    if INDEX_NAME in [index.name for index in pinecone.list_indexes()]:
        pinecone.delete_index(INDEX_NAME)
        
    pinecone.create_index(
        name=INDEX_NAME, 
        dimension=model.get_sentence_embedding_dimension(), 
        metric='cosine',
        spec=ServerlessSpec(cloud='aws', region='us-east-1')
        )
    
    ret             = pinecone.Index(INDEX_NAME)
    
    return ret


# -----------------------------------------------------------------------------
@ht.timer
def create_embeddings_upsert_to_pinecone(pdict, model, vecdb_index, texts): 
    """Creates embeddings and upserts them to Pinecone"""
    
    batch_size              = pdict['batch_size']
    vector_limit            = pdict['vector_limit'] 
    questions               = texts[:vector_limit]
    
    # questions               = texts # piece[:vector_limit]

    for i in tqdm(range(0, len(questions), batch_size)):
        # find end of batch
        i_end = min(i+batch_size, len(questions))
        # create IDs batch
        ids = [str(x) for x in range(i, i_end)]
        # create metadata batch
        metadatas = [{'text': text} for text in questions[i:i_end]]
        # create embeddings
        xc = model.encode(questions[i:i_end])
        # create records list for upsert
        records = zip(ids, xc, metadatas)
        # upsert to Pinecone
        vecdb_index.upsert(vectors=records)
        
        return vecdb_index

