from app.utils.embeddings import generate_embedding
from app.db.vector_store import add_text, search

def add_new_text(text: str):
    vector = generate_embedding(text)
    add_text(text, vector)
    return {"message": "Text added successfully."}

def search_similar_texts(query: str, top_k: int = 3):
    query_vector = generate_embedding(query)
    results = search(query_vector, top_k)
    return results