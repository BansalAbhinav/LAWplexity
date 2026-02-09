import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0,
    google_api_key=os.getenv("GEMINI_API_KEY")
)

def ask_llm(query: str) -> str:
    response = llm.invoke([HumanMessage(content=query)])
    return response.content