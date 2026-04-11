"""LLM client using LangChain with OpenRouter (OpenAI-compatible API)."""

import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# 🔥 IMPORTANT: OpenRouter config (acts like OpenAI)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # use OpenRouter key
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")  # https://openrouter.ai/api/v1

# initialize LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    openai_api_key=OPENAI_API_KEY,
    openai_api_base=OPENAI_BASE_URL,
)

parser = StrOutputParser()


async def call_openrouter(prompt: str) -> str:
    """
    Send prompt to LLM using LangChain and return raw text output.
    Keeps same interface as before (so services don't break).
    """
    chain = llm | parser

    # LangChain is sync by default → wrap safely
    return await chain.ainvoke(prompt)