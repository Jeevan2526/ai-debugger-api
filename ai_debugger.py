import os
import sys
from dotenv import load_dotenv
from google import genai

# --- PART 1: CONFIGURATION ---
def configure_client():
    """Loads the API key safely and connects to Google."""
    
    # Load environment variables from the .env file
    load_dotenv()
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ CRITICAL ERROR: GEMINI_API_KEY not found.")
        print("   -> Did you create the .env file?")
        print("   -> Is the variable name correct?")
        sys.exit(1)
    
    # Connect using the modern Client
    try:
        client = genai.Client(api_key=api_key)
        return client
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        sys.exit(1)

# --- PART 2: THE AI LOGIC ---
def analyze_error(client, error_message):
    """Sends the error to Gemini 2.0 Flash for a fix."""
    
    prompt = f"""
    You are a Senior Python Engineer.
    
    My Code Failed with this Error:
    {error_message}
    
    Please:
    1. Explain the root cause in ONE sentence.
    2. Provide the corrected Python code block.
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"AI Error: {e}"

# --- PART 3: THE USER INTERFACE (CLI) ---
if __name__ == "__main__":
    # 1. Setup
    client = configure_client()
    
    print("\n" + "="*50)
    print("🤖  AI DEBUGGER READY (v2.0)")
    print("    Paste your error message below.")
    print("    Press Ctrl+Z (Windows) or Ctrl+D (Mac) then Enter to send.")
    print("="*50 + "\n")
    
    # 2. Read Input (Handles multi-line errors)
    try:
        user_input = sys.stdin.read()
        
        if not user_input.strip():
            print("⚠️  No error message provided. Exiting.")
        else:
            print("\n⏳  Analyzing your bug...")
            result = analyze_error(client, user_input)
            
            print("\n" + "-"*50)
            print("✅  AI FIX:")
            print("-"*50)
            print(result)
            print("-"*50 + "\n")
            
    except KeyboardInterrupt:
        print("\nExiting...")