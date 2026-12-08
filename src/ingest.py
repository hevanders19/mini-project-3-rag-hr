from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions

DATA_PATH = Path("data/kebijakan_hr_perusahaan.txt")
DB_PATH = "vector_db"
COLLECTION_NAME = "kebijakan_hr"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

def load_and_chunk(file_path: Path) -> list[dict]:
    raw_text = file_path.read_text(encoding="utf-8").strip()
    sections = [sec.strip() for sec in raw_text.split("\n\n") if sec.strip()]

    chunks = []
    for idx, sec in enumerate(sections, start=1):
        first_line = sec.splitlines()[0]
        pasal_title = first_line.strip("[]")
        chunks.append(
            {
                "id": f"chunk_{idx}",
                "text": sec,
                "metadata": {
                    "source": file_path.name,
                    "pasal": pasal_title,
                },
            }
        )
    return chunks

def build_index():
    chunks = load_and_chunk(DATA_PATH)
    print(f"Total chunks terbentuk: {len(chunks)}\n")

    # Tampilkan 1 contoh chunk supaya bisa kita periksa isinya
    print("=== CONTOH CHUNK 1 ===")
    print("ID     :", chunks[0]["id"])
    print("Sumber :", chunks[0]["metadata"])
    print("Isi    :\n", chunks[0]["text"])
    print("=" * 40)

    # 1. Buka/buat folder database ChromaDB
    client = chromadb.PersistentClient(path=DB_PATH)
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )

    # 2. Hapus koleksi lama (jika pernah dijalankan sebelumnya) supaya tidak dobel
    if COLLECTION_NAME in [c.name for c in client.list_collections()]:
        client.delete_collection(name=COLLECTION_NAME)

    # 3. Buat tabel/koleksi baru dan masukkan semua chunks
    collection = client.create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"},
    )
    collection.add(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        metadatas=[c["metadata"] for c in chunks],
    )
    print(f"Berhasil! {collection.count()} chunks tersimpan di '{DB_PATH}/'.")


if __name__ == "__main__":
    build_index()