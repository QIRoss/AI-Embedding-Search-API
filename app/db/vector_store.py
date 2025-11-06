import faiss
import numpy as np

EMBEDDING_DIM = 384

index = faiss.IndexFlatL2(EMBEDDING_DIM)

texts = []

def add_text(text: str, vector: np.ndarray):
    global texts
    index.add(np.array([vector]).astype("float32"))
    texts.append(text)

def search(query_vector: np.ndarray, top_k: int = 3):
    D, I = index.search(np.array([query_vector]).astype("float32"), top_k)
    results = [{"text": texts[i], "distance": float(D[0][j])} for j, i in enumerate(I[0])]
    return results
