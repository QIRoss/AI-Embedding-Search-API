from pydantic import BaseModel

class TextIn(BaseModel):
    text: str

class SearchQuery(BaseModel):
    query: str
    top_k: int = 3