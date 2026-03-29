from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.api import router
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title="Bhagavad Gita for Modern Problems")

# Enable CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")

@app.get("/")
def read_root():
    return {"status": "Bhagavad Gita API is running."}
