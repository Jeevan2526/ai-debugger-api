import streamlit as st
import requests

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Code Fixer",
    page_icon="🤖",
    layout="centered"
)

# --- HEADER ---
st.title("🤖 AI Code Debugger")
st.markdown("### Paste your error message below, and I'll fix it.")

# --- SIDEBAR INFO ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=100)
    st.header("How it works")
    st.write("1. Python Error occurs.")
    st.write("2. Paste it here.")
    st.write("3. AI explains & fixes it.")
    st.info("Powered by Google Gemini 2.0 & FastAPI")

# --- MAIN INPUT ---
error_input = st.text_area("❌ Error Message:", height=150, placeholder="Example: IndexError: list index out of range")

# --- THE LOGIC ---
if st.button("✨ Analyze & Fix"):
    if not error_input:
        st.warning("Please paste an error message first!")
    else:
        with st.spinner("Consulting the AI..."):
            try:
                # ---------------------------------------------------------
                # CRITICAL: We connect to YOUR LIVE CLOUD API here!
                # ---------------------------------------------------------
                api_url = "https://ai-debugger-api.onrender.com/analyze_error"
                payload = {"error_message": error_input}
                
                response = requests.post(api_url, json=payload)
                
                if response.status_code == 200:
                    data = response.json()
                    st.success("Analysis Complete!")
                    st.subheader("💡 The Fix:")
                    # We use markdown to make the code look pretty
                    st.markdown(data['fix'])
                else:
                    st.error(f"Server Error: {response.status_code}")
            
            except Exception as e:
                st.error(f"Connection Failed: {e}")

# --- FOOTER ---
st.markdown("---")
st.caption("Built by Jeevan Singh • Deployed on Render")