import json
import chromadb
from chromadb.config import Settings

# --- 1. Load your JSON chunks ---
with open("contract_law_chunks.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# If it's a list, extract text properly:
texts = [item["text"] for item in data]

# --- 2. Create NEW Chroma persistent client ---
client = chromadb.PersistentClient(path="./contract_law_db")

# --- 3. Create / load a collection ---
collection = client.get_or_create_collection(
    name="contract_law",
    metadata={"hnsw:space": "cosine"}   # optional
)

# --- 4. Insert chunks into Chroma ---
collection.add(
    documents=texts,
    ids=[f"chunk_{i}" for i in range(len(texts))]
)

print("Saved chunks successfully into ChromaDB!")
