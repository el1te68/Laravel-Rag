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


response = client.embeddings.create(
    model="text-embedding-nomic-embed-text-v1.5",
    input=query
)


query_embedding = response.data[0].embedding


results = collection.query(
    query_embeddings=[query_embedding],
    n_results=5
)


for i, doc in enumerate(
    results["documents"][0]
):

    print("\n")
    print("=" * 80)

    print(
        f"Result {i+1}"
    )

    print(
    results["metadatas"][0][i]
    )

    print(doc[:1000])

    print("=" * 80)
