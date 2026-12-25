
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sarvamai import SarvamAI

# Load environment variables
load_dotenv()

# Initialize Sarvam
api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    raise RuntimeError("SARVAM_API_KEY is missing")

client = SarvamAI(
    api_subscription_key=api_key
)

# Initialize FastAPI
app = FastAPI(title="DOIT AI Backend")

# Allow React frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Welcome to DOIT AI!",
        "status": "Backend running"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    try:
        response = client.chat.completions_v2(
            model="sarvam-105b",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are DOIT AI, a personal AI execution assistant.

                    Your purpose is to help users overcome
                    procrastination and complete everyday tasks.

                    Be friendly, practical and action-oriented.

                    Help users:
                    1. Understand their goals.
                    2. Break large tasks into smaller steps.
                    3. Prioritize tasks.
                    4. Suggest realistic next actions.

                    Do not claim to have executed an action
                    unless an execution tool confirms it.
                    """
                },
                {
                    "role": "user",
                    "content": request.message
                }
            ],
        )

        answer = response.choices[0].message.content

        return {
            "success": True,
            "reply": answer
        }

    except Exception as error:
        print("Sarvam API error:", str(error))

        raise HTTPException(
            status_code=500,
            detail="Unable to process your request"
        )
