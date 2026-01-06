from app.db import collection
from app.utils import embed_text
import ollama

def ask_question(question: str):
    query_embedding = embed_text(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    context = " ".join(results["documents"][0])

    prompt = f"""
You are a document assistant.
Answer ONLY from the given context.
If not found, say "Not available in documents".

Context:
{context}

Question:
{question}
"""

    response = ollama.generate(
        model="llama3",
        prompt=prompt
    )
    
    return response["response"]
