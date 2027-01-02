# config.example.py
# Rinomina questo file in config.py e inserisci le tue chiavi API
import os


class Config:
    DOCUMENTS_DIR = "resumes"
    COLLECTION_NAME = "CVs"
    PERSISTENT_DIR = "data/chromadb"

    # Embedding
    MODEL_NAME = "text-embedding-3-small"
    OPENAI_KEY = "inserisci_qui_la_tua_openai_api_key"

    # Completamento
    ### Opzione 1: Ollama (locale)
    # LLM_MODEL = "llama3.2"
    # AI_API_URL = "http://localhost:11434/v1"
    # AI_API_KEY = "ollama"

    ### Opzione 2: OpenAI
    LLM_MODEL = "gpt-4o-mini"
    LLM_MODEL_LOW = "gpt-4o-mini"
    AI_API_URL = "https://api.openai.com/v1/"
    AI_API_KEY = "inserisci_qui_la_tua_ai_api_key"
