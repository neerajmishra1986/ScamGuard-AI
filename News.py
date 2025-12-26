import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

st.set_page_config(
    page_title="News Search AI",
    page_icon="📰",
    layout="centered"
)

st.title("📰 News Search AI")
st.subheader("Search for latest news using Gemini AI")

st.write(
    "Enter a search term below to find the latest news and information."
)

user_input = st.text_area(
    "Enter search term",
    height=100,
    placeholder="Example: AI advancements, climate change, technology trends"
)

if st.button("Search News"):
    if not user_input.strip():
        st.warning("Please enter a search term.")
    else:
        with st.spinner("Searching for news..."):
            try:
                # Initialize Gemini model with search grounding
                model = genai.GenerativeModel(
                    model_name="gemini-2.0-flash-exp",
                    tools="google_search_retrieval"
                )
                
                # Create prompt for news search
                prompt = f"""
                Search for the latest news and information about: {user_input}
                
                Please provide:
                1. A summary of the most recent and relevant news
                2. Key developments and trends
                3. Important facts and statistics
                4. Sources and dates where available
                
                Focus on credible, recent information from reliable sources.
                """
                
                # Generate response with search grounding
                response = model.generate_content(prompt)
                
                st.success("Search Complete!")
                
                st.markdown("### 🔍 News Summary")
                st.markdown(response.text)
                
                # Display grounding metadata if available
                if hasattr(response, 'candidates') and response.candidates:
                    candidate = response.candidates[0]
                    if hasattr(candidate, 'grounding_metadata'):
                        st.markdown("### 📚 Sources")
                        metadata = candidate.grounding_metadata
                        if hasattr(metadata, 'search_entry_point'):
                            st.info(f"Search query used: {metadata.search_entry_point.rendered_content}")
                        
                        if hasattr(metadata, 'grounding_chunks'):
                            with st.expander("View Source Details"):
                                for i, chunk in enumerate(metadata.grounding_chunks, 1):
                                    if hasattr(chunk, 'web'):
                                        st.write(f"**Source {i}:** {chunk.web.uri}")
                
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.info("Make sure you have set your GOOGLE_API_KEY in the .env file")