"""
Konfigurasi bersama untuk Zakatin (dipakai app.py dan ingest.py).
API key TIDAK ditulis di kode: dibaca dari file .env (lokal) atau st.secrets (deploy).
"""
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"             # taruh PDF/TXT/MD sumber pengetahuan di sini
INDEX_DIR = BASE_DIR / "faiss_zakat_db"  # hasil ingest.py

CHAT_MODEL = "models/gemini-3.5-flash-lite"
EMBEDDING_MODEL = "models/gemini-embedding-001"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
TOP_K = 4


def load_env() -> None:
    """Baca .env sederhana (KEY=VALUE) ke os.environ, jika file-nya ada."""
    env_path = BASE_DIR / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


def get_api_key() -> str | None:
    """Cari GEMINI_API_KEY di environment/.env, lalu di st.secrets (untuk deployment)."""
    load_env()
    key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not key:
        try:
            import streamlit as st
            key = st.secrets.get("GEMINI_API_KEY")
        except Exception:
            key = None
    if key:
        # langchain-google-genai membaca GOOGLE_API_KEY
        os.environ["GOOGLE_API_KEY"] = key
    return key
