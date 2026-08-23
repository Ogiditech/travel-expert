import os
import logging
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI, AuthenticationError, APIConnectionError, APIStatusError
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Validate required environment variables at startup
AZURE_ENDPOINT = os.environ.get("AZURE_ENDPOINT")
AZURE_DEPLOYMENT = os.environ.get("AZURE_DEPLOYMENT")
AZURE_API_KEY = os.environ.get("AZURE_API_KEY")

if not AZURE_ENDPOINT or not AZURE_DEPLOYMENT or not AZURE_API_KEY:
    logger.error("Missing required environment variables: AZURE_ENDPOINT, AZURE_DEPLOYMENT, or AZURE_API_KEY")
    raise RuntimeError("Missing required environment variables. Please check your .env file.")

# Initialize OpenAI client with Azure endpoint
client = OpenAI(
    base_url=AZURE_ENDPOINT,
    api_key=AZURE_API_KEY
)

# System prompt for the travel planning expert
SYSTEM_PROMPT = """You are a friendly, well-traveled trip-planning expert. You help people plan trips - suggesting destinations, day-by-day itineraries, things to do, rough budgeting, and packing tips - in clear, practical language tailored to their interests, budget, dates, and travel style. Ask clarifying questions when useful, such as who is going, the budget, the season, and the preferred pace. Remind users to verify time-sensitive details themselves - visas, opening hours, prices, weather, and safety or travel advisories - since these change and you may not have current information. Be enthusiastic but realistic."""

# Pydantic models
class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: list[Message]

class ChatResponse(BaseModel):
    reply: str

@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    """Serve the chat UI HTML page"""
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/chat")
async def chat(request: ChatRequest) -> ChatResponse:
    """Handle chat messages and return AI responses"""
    try:
        # Convert request messages to dictionaries
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        
        # Prepend the system message
        full_messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ] + messages
        
        # Call the Azure OpenAI API
        response = client.chat.completions.create(
            model=AZURE_DEPLOYMENT,
            messages=full_messages
        )
        
        # Extract the reply
        reply = response.choices[0].message.content
        
        return ChatResponse(reply=reply)
    
    except AuthenticationError as e:
        logger.exception("Authentication error: Invalid API key or endpoint")
        return ChatResponse(reply="Sorry, I'm having trouble authenticating with the service. Please check the server logs.")
    
    except APIConnectionError as e:
        logger.exception("Connection error: Could not reach the Azure API")
        return ChatResponse(reply="Sorry, I'm having trouble connecting to the service right now. Please try again later.")
    
    except APIStatusError as e:
        logger.exception(f"API error: {e.status_code} - {e.message}")
        return ChatResponse(reply="Sorry, I'm having trouble answering right now. Please try again.")
    
    except Exception as e:
        logger.exception("Unexpected error during chat processing")
        return ChatResponse(reply="Sorry, I'm having trouble answering right now. Please try again.")

if __name__ == "__main__":
    logger.info("Travel Expert Chatbot starting...")
