import os
from dotenv import load_dotenv
from google import genai
from crewai_tools import SerperDevTool
from langchain_google_genai import ChatGoogleGenerativeAI
from crewai import LLM
from crewai import LLM, BaseLLM
from typing import Any, Dict, List, Optional, Union
import requests


load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
USE_LOCAL = os.getenv("USE_LOCAL", "false").lower() == "true"





load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
USE_LOCAL = os.getenv("USE_LOCAL", "false").lower() == "true"

# ====================
# GEMINI LLM (Using CrewAI's native LLM class)
# ====================

gemini_llm = LLM(
    model="google/gemini-2.5-flash",  # Adjust if needed (e.g., "google/gemini-1.5-pro")
    api_key=GOOGLE_API_KEY,
    temperature=0.7,
    max_tokens=2048
)

# ================================
# CUSTOM LOCAL LLM (FALCON-7B-INSTRUCT via Custom Endpoint)
# ================================

class CustomLocalLLM(BaseLLM):
    def __init__(self, endpoint_url: str, temperature: float = 0.7, max_tokens: int = 2048):
        super().__init__(model="falcon-7b-instruct", temperature=temperature)
        self.endpoint_url = endpoint_url
        self.max_tokens = max_tokens  # Added for consistency with Gemini

    def call(self, messages: Union[str, List[Dict[str, str]]], tools: Optional[List[dict]] = None,
             callbacks: Optional[List[Any]] = None, available_functions: Optional[Dict[str, Any]] = None,
             **kwargs) -> Union[str, Any]:  # Added **kwargs to handle unexpected args from CrewAI
        """
        Call the custom endpoint with formatted prompt.
        Absorbs extra kwargs for compatibility with CrewAI's LLM calling logic.
        """
        # Format messages into a single prompt
        if isinstance(messages, str):
            prompt = messages
        elif isinstance(messages, list):
            prompt = "\n".join(m.get("content", "") for m in messages if isinstance(m, dict))
        else:
            raise ValueError("Messages must be a string or list of dicts.")

        try:
            # Add headers for ngrok compatibility (bypasses browser warnings and mimics browser request)
            headers = {
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
                "ngrok-skip-browser-warning": "true"  # Bypasses ngrok interstitial
            }
            # Call the custom endpoint
            response = requests.post(
                self.endpoint_url,
                json={
                    "prompt": prompt,
                    "max_length": min(self.max_tokens, 800)  # Cap at endpoint's limit if needed
                },
                headers=headers,  # Added headers
                timeout=30
            )
            response.raise_for_status()  # Raise on HTTP errors
            return response.json().get("generated_text", "")  # Safely get the text, default to empty string
        except requests.RequestException as e:
            raise RuntimeError(f"Endpoint request failed: {str(e)}")  # Robust error handling

    def supports_function_calling(self) -> bool:
        return False  # Endpoint doesn't support tools/function calling

    def supports_stop_words(self) -> bool:
        return False  # No stop word support

    def get_context_window_size(self) -> int:
        return 2048  # Falcon-7B context window

# Instantiate local LLM
local_llm = CustomLocalLLM(
    endpoint_url="https://syndiotactic-bonded-dian.ngrok-free.dev/generate",  # Appended /generate to fix 404
    temperature=0.7,
    max_tokens=2048
)

# ====================
# SWITCHING LLMs
# ====================

default_llm = local_llm if USE_LOCAL else gemini_llm

# ==================
# TOOLS
# ==================

search_tool = SerperDevTool()