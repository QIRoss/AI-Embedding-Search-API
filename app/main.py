from fastapi import FastAPI
from app.schemas.text_schema import TextIn, SearchQuery
from app.crud.text_crud import add_new_text, search_similar_texts

app = FastAPI(title="AI Embedding Search API")

@app.post("/add_text")
def add_text_endpoint(item: TextIn):
    return add_new_text(item.text)

@app.post("/search")
def search_endpoint(query: SearchQuery):
    results = search_similar_texts(query.query, query.top_k)
    return {"results": results}
