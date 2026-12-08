import chromadb
from chromadb.utils import embedding_functions

DB_PATH = "vector_db"
COLLECTION_NAME = "kebijakan_hr"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
#Membuka Database & Mencari Pasal
def retrieve_top_k(query: str, k: int = 2) -> list[dict]:
    client = chromadb.PersistentClient(path=DB_PATH)
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )
    collection = client.get_collection(name=COLLECTION_NAME, embedding_function=ef)

    results = collection.query(query_texts=[query], n_results=k)
#Merapikan Hasil & Skor Kemiripan
    retrieved = []
    for doc, meta, dist in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        retrieved.append(
            {
                "text": doc,
                "pasal": meta["pasal"],
                "similarity": round(1 - dist, 4),
            }
        )
    return retrieved
#Blok Pengujian
if __name__ == "__main__":
    hasil = retrieve_top_k("Kalau sakit 3 hari syaratnya apa?", k=2)
    for item in hasil:
        print(f"Skor: {item['similarity']} | {item['pasal']}")
        print(item["text"], "\n")