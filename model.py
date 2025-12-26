import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

def build_scam_classifier_chain():
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables")
    
    # Use the FULL model path that v1beta expects
    llm = ChatGoogleGenerativeAI(
        model="models/gemini-1.5-flash-latest",  # Full path with "models/" prefix
        google_api_key=api_key,
        temperature=0.7,
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a scam detection expert. Analyze messages for scam indicators."),
        ("human", "{user_message}")
    ])
    
    chain = prompt | llm | StrOutputParser()
    
    return chain