"""
Membangun basis data vektor FAISS dari dokumen di folder data/ (PDF, TXT, MD).
Jalankan sekali, dan ulangi setiap dokumen sumber berubah:
    python ingest.py
"""
import time
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

import config


def load_documents():
    docs = []
    files = sorted(p for p in config.DATA_DIR.rglob("*") if p.is_file())
    for path in files:
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            loaded = PyPDFLoader(str(path)).load()
        elif suffix in (".txt", ".md"):
            loaded = TextLoader(str(path), encoding="utf-8").load()
        else:
            continue
        for d in loaded:
            d.metadata["source"] = path.name
        print(f"  + {path.name}: {len(loaded)} bagian")
        docs += loaded
    return docs


def main():
    if not config.get_api_key():
        raise SystemExit("GEMINI_API_KEY belum diatur (buat file .env, lihat .env.example).")
    print(f"Membaca dokumen dari {config.DATA_DIR} ...")
    docs = load_documents()
    if not docs:
        raise SystemExit("Tidak ada dokumen (.pdf/.txt/.md) di folder data/.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE, chunk_overlap=config.CHUNK_OVERLAP)
    chunks = splitter.split_documents(docs)
    print(f"Total potongan teks (chunk): {len(chunks)}")

    embeddings = GoogleGenerativeAIEmbeddings(model=config.EMBEDDING_MODEL)
    batch = 40
    store = None
    for i in range(0, len(chunks), batch):
        part = chunks[i:i + batch]
        for percobaan in range(5):
            try:
                if store is None:
                    store = FAISS.from_documents(part, embeddings)
                else:
                    store.add_documents(part)
                break
            except Exception as err:
                if "429" in str(err) or "RESOURCE_EXHAUSTED" in str(err):
                    print("  kena batas kuota, menunggu 60 detik...")
                    time.sleep(60)
                else:
                    raise
        else:
            raise SystemExit("Gagal setelah 5 percobaan. Coba lagi beberapa menit lagi.")
        print(f"  embedding {min(i + batch, len(chunks))}/{len(chunks)}")
        time.sleep(30)  # jaga di bawah 100 permintaan/menit

    store.save_local(str(config.INDEX_DIR))
    print(f"Selesai. Indeks disimpan di {config.INDEX_DIR}")


if __name__ == "__main__":
    main()