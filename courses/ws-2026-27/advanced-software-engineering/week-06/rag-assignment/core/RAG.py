import core.HelperTools       as ht
# from config                   import pdict

# -----------------------------------------------------------------------------
@ht.timer
def run_retrieval(model_vecdb, index, query, n_res):
    embedding = model_vecdb.encode(query).tolist()
    results = index.query(top_k=n_res, vector=embedding, include_metadata=True, include_values=False)
    for result in results['matches']:
        print(f"{round(result['score'], 2)}: {result['metadata']['Text']}")
    return results

# -----------------------------------------------------------------------------
@ht.timer
def run_retrieval1(model_vecdb, index, query, n_res):
    embedding = model_vecdb.encode(query).tolist()
    results = index.query(top_k=n_res, vector=embedding, include_metadata=True, include_values=False)
    
    res = []
    for result in results['matches']:
        newrow = result #  f"{round(result['score'], 2)}: {result['metadata']['Text']}"
        res.append(newrow)
        
    return res

