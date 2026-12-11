# Main entry point for the RAG Chatbot
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI System Engineer Support Agent",
    description="Agentic AI IT Helpdesk Support System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "AI Support System API is running"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
if __name__ == "__main__":
    print("RAG Chatbot is ready!")
