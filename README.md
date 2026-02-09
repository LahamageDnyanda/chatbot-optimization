🛍️ Flipkart Customer Support Chatbot (Nova)
🤖 Overview

Nova is an intelligent, context-aware customer support chatbot designed to act as Flipkart’s virtual assistant.
It can handle user queries related to orders, refunds, returns, offers, product recommendations, and comparisons, just like a real Flipkart support agent.

Nova uses:

🧠 Gemini API for conversational intelligence

🗂️ MongoDB for persistent and contextual memory

⚙️ FastAPI for backend logic and communication

💬 Streamlit for a sleek, user-friendly chat interface

🔍 LlamaIndex for memory management and context optimization

⚙️ Features

✅ Persistent Chat Memory — remembers past conversations per user
✅ Context-Aware Responses — replies based on chat history + stored knowledge
✅ Flipkart Domain Intelligence — knows refund policies, offers, product details, and comparisons
✅ Gemini-Powered Generation — natural and human-like conversation
✅ Secure Environment Setup — all keys stored in .env
✅ Streamlit Frontend — clean UI with real-time chat display
✅ FastAPI Backend — high-performance, scalable chat engine

🏗️ Project Structure
chatbot/
├── backend/
│   ├── main.py              # FastAPI app (routes & logic)
│   ├── db.py                # MongoDB connection
│   ├── models.py            # Pydantic schemas
│   ├── memory.py            # Embeddings + memory retrieval
│   ├── prompts.py           # System prompt templates
│   ├── llm_adapter.py       # Gemini API integration
├── frontend/
│   └── app.py               # Streamlit user interface
├── .env.example             # Environment variable template
├── requirements.txt         # Python dependencies
└── README.md

🧰 Tech Stack
Component	Technology
Frontend	Streamlit
Backend	FastAPI
Database	MongoDB
Vector Store	MongoDB Embeddings / LlamaIndex
Language Model	Gemini (via Google API)
Embeddings	Sentence Transformers
Language	Python 3.10+

⚙️ Setup Instructions
🧩 Step 1 — Clone the Repository
git clone https://github.com/yourusername/flipkart-chatbot.git
cd flipkart-chatbot

🧱 Step 2 — Create and Activate Virtual Environment
On Windows:
python -m venv venv
venv\Scripts\activate

On Mac/Linux:
python3 -m venv venv
source venv/bin/activate

📦 Step 3 — Install Dependencies
pip install -r requirements.txt

🔑 Step 4 — Configure Environment Variables

Create a .env file in the root folder (based on .env.example) and add your keys:

MONGODB_URI=mongodb+srv://<username>:<password>@cluster0.mongodb.net/chatbot
GEMINI_API_ENDPOINT=https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
API_URL=http://localhost:8000
VECTOR_EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
MAX_CONTEXT_MESSAGES=10


🔗 Get your Gemini API key from Google AI Studio

🚀 Step 5 — Run the Backend Server
uvicorn backend.main:app --reload --port 8000


This starts your FastAPI chatbot API on
👉 http://localhost:8000

💬 Step 6 — Run the Streamlit Frontend
cd frontend
streamlit run app.py


Then open the link shown in your terminal, e.g.
👉 http://localhost:8501

🧠 How It Works

User sends a message from the Streamlit UI

FastAPI backend stores it in MongoDB (persistent memory)

Gemini API processes the message + context + Flipkart system prompt

Backend sends response back to frontend

Chat history is saved and contextually used for future queries

🛒 Example Conversations

User: My order hasn’t arrived yet.
Nova: I’m sorry for the delay! It seems your order is in transit and should arrive by tomorrow evening.

User: Any offers on iPhones?
Nova: Yes! Flipkart currently offers up to ₹5,000 instant discount on iPhones using HDFC Bank cards.

User: Compare iPhone 15 and Samsung S24.
Nova: Sure! The iPhone 15 offers better optimization and camera quality, while the S24 features a smoother 120Hz display.

🧾 Environment File (.env.example)
MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/chatbot
GEMINI_API_ENDPOINT=https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent
GEMINI_API_KEY=your_gemini_api_key
API_URL=http://localhost:8000
VECTOR_EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
MAX_CONTEXT_MESSAGES=10

🧩 Future Enhancements

🧾 Add intent classification (order/refund/offer detection)

📊 Admin dashboard for chat analytics

🧠 Integration with ChromaDB or Pinecone for scalable vector storage

💬 Multilingual support (English + Hindi)

🔒 OAuth-based user authentication

