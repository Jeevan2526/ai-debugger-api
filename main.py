from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import ai_debugger  # We import your previous file as a module!

app = FastAPI()

# 1. Initialize the AI Client once when the server starts
try:
   client = ai_debugger.configure_client()
   print("✅ AI System Online")
except SystemExit:
    print("❌ API Key missing! Check .env")

# 2. Define the "Request Body" (What data we expect from users)
class ErrorRequest(BaseModel):
    error_message: str

# 3. Create the Endpoint (The "Order")
@app.post("/analyze_error")
def analyze(request: ErrorRequest):
    """Takes an error message and returns the AI fix."""
    if not request.error_message:
        raise HTTPException(status_code=400, detail="Error message cannot be empty")
    
    # Call your existing logic
    fix = ai_debugger.analyze_error(client, request.error_message)
    
    return {"status": "success", "fix": fix}

# 4. A simple health check
@app.get("/")
def home():
    return {"message": "AI Debugger API is running!"}