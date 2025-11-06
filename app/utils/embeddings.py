from sentence_transformers import SentenceTransformer
import numpy as np

# forces the use of CPU
model = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")

def generate_embedding(text: str) -> np.ndarray:
    return model.encode([text])[0]