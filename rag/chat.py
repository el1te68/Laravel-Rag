import os

import chromadb

from openai import OpenAI


client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)


BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)


db = chromadb.PersistentClient(
    path=os.path.join(
        BASE_DIR,
        "vectorstore",
        "db"
    )
)


collection = db.get_collection(
    "laravel_docs"
)


query = input(
    "Question: "
)


embedding_response = client.embeddings.create(
    model="text-embedding-nomic-embed-text-v1.5",
    input=query
)

query_embedding = (
    embedding_response
    .data[0]
    .embedding
)


results = collection.query(
    query_embeddings=[query_embedding],
    n_results=5
)


context = "\n\n".join(
    results["documents"][0]
)



prompt = f"""
You are a Laravel documentation assistant.

Answer ONLY using the context below.

If the answer is not found,
say "I don't know".

Context:

{context}

Question:

{query}
"""

response = client.chat.completions.create(
    model="gemma-3-4b-it",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0
)


answer = (
    response
    .choices[0]
    .message
    .content
)


print("\n")
print("=" * 80)
print(answer)
print("=" * 80)