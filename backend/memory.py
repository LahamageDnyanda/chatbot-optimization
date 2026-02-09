# backend/memory.py
from sentence_transformers import SentenceTransformer
import numpy as np
from bson.objectid import ObjectId
from .db import embeddings_coll
import os
from dotenv import load_dotenv

load_dotenv()
MODEL_NAME = os.getenv("VECTOR_EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
embedder = SentenceTransformer(MODEL_NAME)

def embed_text(text: str):
    vec = embedder.encode(text, convert_to_numpy=True)
    return vec.astype(float).tolist()

def store_memory(user_id: str, text: str, meta: dict = None):
    vec = embed_text(text)
    doc = {
        "user_id": user_id,
        "text": text,
        "vec": vec,
        "meta": meta or {}
    }
    res = embeddings_coll.insert_one(doc)
    return str(res.inserted_id)

def _cosine(a, b):
    a = np.array(a); b = np.array(b)
    if np.linalg.norm(a)==0 or np.linalg.norm(b)==0: return 0.0
    return float(np.dot(a,b) / (np.linalg.norm(a)*np.linalg.norm(b)))

def retrieve_similar(user_id: str, query: str, k: int = 5):
    qv = embed_text(query)
    # naive: fetch user docs for this user, compute cosine on app side (OK for small scale)
    docs = list(embeddings_coll.find({"user_id": user_id}))
    scored = []
    for d in docs:
        score = _cosine(qv, d.get("vec", []))
        scored.append((score, d))
    scored.sort(key=lambda x: x[0], reverse=True)
    top = [d for s,d in scored[:k]]
    return top
