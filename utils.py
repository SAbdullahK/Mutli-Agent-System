# import os
# from dotenv import load_dotenv
# from google import genai
# from crewai_tools import SerperDevTool
# from crewai import LLM

# load_dotenv()
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
# SERPER_API_KEY = os.getenv("SERPER_API_KEY")

# # Custom Gemini call

# def gemini_call(prompt: str, max_tokens : int = 2048, temperature : float = 0.7) -> str:
#     genai.configure(api_key=GOOGLE_API_KEY)
#     model = genai.GenerativeModel(
#         model_name="gemini-1.5-flash",
#         generation_config= genai.GenerationConfig(
#             max_output_tokens= max_tokens,
#             temperature = temperature
#         ),
#     )
#     response = model.generate_content(prompt)
#     return response.text

# default_llm = gemini_call
# # Tools
# search_tools = SerperDevTool()


# utils.py
import os
from dotenv import load_dotenv
from google import genai
from crewai_tools import SerperDevTool
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

# Custom LLM using LangChain's Google Generative AI integration
default_llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.7,
    max_tokens=2048
)

# Tools
search_tool = SerperDevTool()
