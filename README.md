# 🤖 Asisten Kebijakan HR (RAG System)

Sistem tanya-jawab otomatis berbasis **Retrieval-Augmented Generation (RAG)** yang dirancang untuk menjawab pertanyaan karyawan seputar kebijakan HR perusahaan secara akurat, lengkap dengan sitasi pasal sumbernya, serta dilengkapi proteksi anti-halusinasi.

---

## 🏗️ Arsitektur Sistem

```text
Dokumen Kebijakan (.txt)
        │
        ▼  [src/ingest.py]
Chunking per Pasal ──► Embedding (all-MiniLM-L6-v2) ──► Vector DB (ChromaDB)
                                                               │
Pertanyaan User ──► Embedding Query ──► Cosine Similarity ─────┘
                                               │
                                    Top-K Pasal Relevan
                                               │
                                               ▼  [src/rag_assistant.py]
                                  LLM (OpenRouter / gpt-4o-mini)
                                               │
                                               ▼
                               Jawaban Faktual + Sitasi Pasal