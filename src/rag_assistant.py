import os
from dotenv import load_dotenv
from openai import OpenAI
from retriever import retrieve_top_k

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)
MODEL_NAME = "openai/gpt-4o-mini"

def ask_hr(question: str, debug: bool = True) -> str:
    # Step A: Retrieval — cari 2 pasal paling relevan
    chunks = retrieve_top_k(question, k=2)

    # --- TAMBAHAN FITUR CEK / DEBUG OUTPUT RETRIEVAL ---
    if debug:
        print("\n[DEBUG - TOP-K RETRIEVED CHUNKS]")
        for i, c in enumerate(chunks, start=1):
            skor = c.get("score", c.get("similarity", "-"))
            cuplikan = c["text"].replace("\n", " ")[:80]
            print(f"  {i}. {c['pasal']} (Skor: {skor}) -> {cuplikan}...")
        print("-" * 50)
    # ---------------------------------------------------

    context = "\n\n".join(
        [f"[{c['pasal']}]\n{c['text']}" for c in chunks]
    )

    # Step B: Generation — suruh LLM menjawab HANYA dari konteks pasal di atas
    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": (
                    "Kamu adalah Asisten Kebijakan HR. Jawab pertanyaan karyawan "
                    "HANYA berdasarkan dokumen kebijakan yang diberikan. "
                    "Selalu sebutkan sumber Pasal-nya. Jika jawabannya tidak ada "
                    "di dokumen, katakan bahwa kebijakan tersebut tidak tersedia."
                ),
            },
            {
                "role": "user",
                "content": f"Dokumen Kebijakan:\n{context}\n\nPertanyaan: {question}",
            },
        ],
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("=== Asisten Kebijakan HR (Ketik 'exit' untuk keluar) ===\n")
    while True:
        tanya = input("Kamu: ").strip()
        if not tanya:
            continue
        if tanya.lower() in {"exit", "keluar", "quit"}:
            print("Sampai jumpa!")
            break
        print(f"\nAsisten:\n{ask_hr(tanya)}\n" + "-" * 50)