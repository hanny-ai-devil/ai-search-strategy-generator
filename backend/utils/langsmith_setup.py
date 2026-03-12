import os
from dotenv import load_dotenv

load_dotenv()


def setup_langsmith():
    if os.getenv("LANGCHAIN_TRACING_V2", "false").lower() == "true":
        os.environ["LANGCHAIN_TRACING_V2"] = "true"
        os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
        os.environ["LANGCHAIN_PROJECT"] = os.getenv(
            "LANGCHAIN_PROJECT", "ai-search-strategy-generator"
        )
        print("[LangSmith] Tracing enabled")
    else:
        print("[LangSmith] Tracing disabled")