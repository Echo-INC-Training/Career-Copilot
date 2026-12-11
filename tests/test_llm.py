"""
Test script for the Groq LLM.
"""

from src.llm import get_llm

llm = get_llm()

response = llm.complete(
    "Reply with exactly: Career Copilot is ready!")

print(response.text)
