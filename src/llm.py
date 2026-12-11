"""
Module for initializing and providing the Groq LLM instance.
"""

import os
from dotenv import load_dotenv
from llama_index.llms.groq import Groq

load_dotenv()

LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

llm = Groq(
    model=LLM_MODEL,
    api_key=GROQ_API_KEY,
)


def get_llm():
    """Returns the configured Groq LLM instance."""
    return llm
