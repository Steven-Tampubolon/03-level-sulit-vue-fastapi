from fastapi import FastAPI
from app.store import get_store
from app.database import initialize_database

initialize_database()
store = get_store()
app = FastAPI()


@app.get('/health')
def health():
    return {"status": "ok"}

@app.get('/api/items')
def list_items():
    return store.list_items()

@app.get('/api/visits')
def list_visits():
    return store["visits"]
