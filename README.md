# Travel Expert Chatbot 🌍✈️

A friendly, intelligent travel-planning chatbot powered by Azure OpenAI. Plan your next adventure with personalized itineraries, destination suggestions, budgeting tips, and packing advice.

## Features

- **AI-Powered Travel Planning**: Get personalized travel suggestions and itineraries
- **Multi-turn Conversations**: Ask follow-up questions and refine your plans
- **Clean Web UI**: Beautiful, responsive chat interface
- **Real-time Responses**: Instant feedback from the AI travel expert
- **Security First**: API keys are never exposed to the frontend

## Stack

- **Backend**: FastAPI + Uvicorn (Python)
- **Frontend**: Single self-contained HTML page (CSS + JavaScript)
- **AI Model**: Azure OpenAI API (GPT-5 mini)

## Prerequisites

- Python 3.8 or higher
- An Azure AI Foundry project with GPT-5 mini deployment
- Your Azure OpenAI endpoint and API key

## Installation & Setup

### 1. Create Virtual Environment

```powershell
python -m venv .venv
```

If `.venv` already exists, skip this step.

### 2. Activate Virtual Environment & Install Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Configure Environment Variables

1. Copy `.env.example` to `.env`:
   ```powershell
   Copy-Item .env.example .env
   ```

2. Open `.env` and fill in your Azure credentials:
   ```
   AZURE_ENDPOINT=https://<your-resource>.services.ai.azure.com/openai/v1
   AZURE_DEPLOYMENT=gpt-5-mini
   AZURE_API_KEY=your-actual-api-key-here
   ```

   **⚠️ IMPORTANT**: 
   - Copy the exact endpoint and deployment name from your Azure AI Foundry deployment page
   - Replace `your-actual-api-key-here` with your real API key
   - **NEVER commit the `.env` file to version control** (it's in `.gitignore`)
   - **NEVER hardcode credentials in code**

### 4. Start the Server

```powershell
.\.venv\Scripts\python.exe -m uvicorn app:app --reload --port 8000
```

You should see output like:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

### 5. Open in Browser

Navigate to:
```
http://localhost:8000
```

You should see the Travel Expert chat interface. Start planning your trip! 🧳

## Troubleshooting

### Issue: "Uvicorn reloading but .env changes don't take effect"

**Problem**: You changed your `.env` file but the chatbot still uses old credentials.

**Solution**: Uvicorn's `--reload` watches `.py` files but **NOT `.env`**. You must fully stop and restart:
1. Press `Ctrl+C` in the terminal to stop the server
2. Make your `.env` changes
3. Run the uvicorn command again

### Issue: "Access denied due to invalid subscription key or wrong API endpoint"

**Problem**: The chatbot returns a 401 authentication error.

**Solution**:
1. Check the terminal output for the actual exception (server logs show the raw error)
2. Verify your `.env` values match your Azure deployment page exactly:
   - Endpoint must end with `/openai/v1`
   - Deployment name must match your Azure model deployment
   - API key must be valid and not expired
3. Make sure you've restarted the server after changing `.env`
4. Try a test request to isolate backend vs. frontend issues (see below)

### Issue: Testing the Backend with PowerShell

If the UI shows errors, test the backend API directly:

```powershell
Invoke-RestMethod -Uri http://localhost:8000/chat -Method Post -ContentType 'application/json' -Body '{"messages":[{"role":"user","content":"hi"}]}'
```

- If this works, the backend is fine and the issue is in the browser/UI
- If it fails, check the terminal logs for the real error (e.g., missing API key, wrong endpoint)
- If you see a 500 error, the server logs will show the actual exception

### Issue: Port 8000 Already in Use

If you see "Address already in use", either:
1. Stop any other app using port 8000
2. Or change the port: `.\.venv\Scripts\python.exe -m uvicorn app:app --reload --port 8001`

### Issue: Module Not Found Errors

If you see "No module named 'fastapi'" or similar:
1. Make sure you activated the venv (first part of step 2)
2. Make sure you installed dependencies (second part of step 2)
3. Try reinstalling: `.\.venv\Scripts\python.exe -m pip install --upgrade -r requirements.txt`

## Important Reminders

⚠️ **Always verify travel details yourself**:
- Visa requirements change frequently
- Business hours, prices, and accessibility details are subject to change
- Weather patterns and safety situations evolve
- Travel advisories can be updated at any time

The Travel Expert provides general guidance and suggestions, but **you are responsible for verifying all time-sensitive information** before booking or traveling.

## Development

To run tests or make changes:

1. Edit `app.py` or `index.html`
2. With `--reload`, changes to `.py` files auto-restart the server
3. HTML/CSS/JS changes are live (just refresh your browser)
4. Remember: **restart the server** when you change `.env`

## License

This project is provided as-is for educational and personal use.
