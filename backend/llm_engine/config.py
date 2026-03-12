import os
from dotenv import load_dotenv

load_dotenv()


def get_llm_config():
    """Current LLM provider ki settings return karta hai."""
    provider = os.getenv("LLM_PROVIDER", "groq")

    configs = {
        "groq": {
            "provider": "groq",
            "model": os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
            "api_key": os.getenv("GROQ_API_KEY", ""),
            "temperature": 0.1,
        },
        "gemini": {
            "provider": "gemini",
            "model": os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
            "api_key": os.getenv("GOOGLE_API_KEY", ""),
            "temperature": 0.1,
        },
        "ollama": {
            "provider": "ollama",
            "model": os.getenv("OLLAMA_MODEL", "llama3.1"),
            "base_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
            "temperature": 0.1,
        },
    }

    return configs.get(provider, configs["groq"])


def get_llm():
    """
    LangChain LLM instance return karta hai.
    Poora project isi function ko call karega.
    """
    config = get_llm_config()
    provider = config["provider"]

    if provider == "groq":
        from langchain_groq import ChatGroq
        return ChatGroq(
            model=config["model"],
            api_key=config["api_key"],
            temperature=config["temperature"],
        )

    elif provider == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(
            model=config["model"],
            google_api_key=config["api_key"],
            temperature=config["temperature"],
        )

    elif provider == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(
            model=config["model"],
            base_url=config["base_url"],
            temperature=config["temperature"],
        )

    else:
        raise ValueError(f"Unknown provider: {provider}")