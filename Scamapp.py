import os
import streamlit as st
import requests
from dotenv import load_dotenv

# Load .env file into environment
load_dotenv()

# Read API keys from environment
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

# Check keys
if not GOOGLE_API_KEY:
    st.error("Missing Google Gemini API key. Set GOOGLE_API_KEY in .env")
    st.stop()

if not NEWS_API_KEY:
    st.error("Missing News API key. Set NEWS_API_KEY in .env")
    st.stop()

# Import Google GenAI after loading key
from google import genai
from google.genai import types

# Configure Gemini
client = genai.Client(api_key=GOOGLE_API_KEY)

# Pick a supported model (you should list models first — see below)
MODEL = "gemini-2.5-flash"

# ---------- Streamlit UI ----------

st.set_page_config(page_title="ScamGuard AI", page_icon="🛡️", layout="centered")

st.title("🛡️ ScamGuard AI")
st.subheader("Detect scam messages using Gemini AI")

user_input = st.text_area(
    "Enter message to analyze:",
    height=150,
)

def classify_message_gemini(message: str) -> str:
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=[
                types.Content(
                    role="user",
                    parts=[types.Part(text=f"Classify this text as SCAM or NOT SCAM and explain briefly:\n{message}")]
                )
            ],
        )
        return response.text.strip()
    except Exception as e:
        return f"Error calling Gemini API: {e}"

def fetch_latest_news(message: str):
    url = f"https://newsapi.org/v2/everything?q={requests.utils.quote(message)}&apiKey={NEWS_API_KEY}"
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        articles = resp.json().get("articles", [])
        if not articles:
            return ["No relevant news found."]
        return [a["title"] for a in articles[:5]]
    except Exception as e:
        return [f"Error fetching news: {e}"]

if st.button("Analyze Message"):
    if not user_input.strip():
        st.warning("Please enter a message.")
    else:
        with st.spinner("Analyzing..."):
            classification_text = classify_message_gemini(user_input)
            news_list = fetch_latest_news(user_input)

        st.markdown("### 🔍 Gemini Classification")
        st.write(classification_text)

        st.markdown("### 📰 Latest Related News")
        for idx, item in enumerate(news_list, start=1):
            st.write(f"{idx}. {item}")
