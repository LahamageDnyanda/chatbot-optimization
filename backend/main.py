# backend/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models import ChatRequest, ChatResponse, ChatMessage
from .db import chats_coll
from .memory import store_memory, retrieve_similar
from .llm_adapter import call_gemini, SYSTEM_PROMPT
from .prompts import build_prompt, sanitize_response
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
MAX_CONTEXT = int(os.getenv("MAX_CONTEXT_MESSAGES", "10"))

app = FastAPI(title="Hybrid Chatbot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def save_chat(user_id: str, role: str, text: str):
    doc = {
        "user_id": user_id,
        "role": role,
        "text": text,
        "timestamp": datetime.utcnow().isoformat()
    }
    chats_coll.insert_one(doc)

def fetch_recent(user_id: str, n: int = 10):
    docs = list(chats_coll.find({"user_id": user_id}).sort("timestamp", -1).limit(n))
    # return in chronological order
    return [{"role": d["role"], "text": d["text"]} for d in reversed(docs)]

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        user_id = req.user_id
        user_msg = req.message.strip()
        if not user_msg:
            raise HTTPException(status_code=400, detail="Empty message")

        # store user message (persistent)
        save_chat(user_id, "user", user_msg)
        # store user message also as memory vector
        try:
            store_memory(user_id, user_msg, meta={"source":"user_message"})
        except Exception as e:
            # fail gracefully
            print("embed/store error:", e)

        # retrieve relevant memories
        retrieved = retrieve_similar(user_id, user_msg, k=5)
        snippets = [r["text"] for r in retrieved]

        # fetch recent conversation for context
        history = fetch_recent(user_id, n=MAX_CONTEXT)

        # build prompt
        prompt = build_prompt(SYSTEM_PROMPT, history, snippets, user_msg)

        # call LLM
        try:
            llm_reply = call_gemini(prompt)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"LLM call failed: {e}")

        # sanitize and guard
        llm_reply = sanitize_response(llm_reply)

        # final store
        save_chat(user_id, "bot", llm_reply)
        # store bot reply in embeddings as well for future retrieval
        try:
            store_memory(user_id, llm_reply, meta={"source":"bot_reply"})
        except Exception as e:
            print("embed/store error:", e)

        return ChatResponse(reply=llm_reply, source_context=snippets)

    except Exception as e:
        import traceback
        print("❌ ERROR in /chat endpoint:", e)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history/{user_id}")
def history(user_id: str, limit: int = 50):
    docs = list(chats_coll.find({"user_id": user_id}).sort("timestamp", -1).limit(limit))
    return [{"role": d["role"], "text": d["text"], "timestamp": d["timestamp"]} for d in docs[::-1]]
