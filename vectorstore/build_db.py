import json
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


chunks_file = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "chunks.json"
)


with open(
    chunks_file,
    encoding="utf-8"
) as f:

    chunks = json.load(f)



db = chromadb.PersistentClient(
    path=os.path.join(
        BASE_DIR,
        "vectorstore",
        "db"
    )
)


collection = db.get_or_create_collection(
    name="laravel_docs"
)



for idx, chunk in enumerate(chunks):

    text = chunk["text"]

    response = client.embeddings.create(
        model="text-embedding-nomic-embed-text-v1.5",
        input=text
    )

    embedding = response.data[0].embedding


    collection.add(

        ids=[str(idx)],

        embeddings=[embedding],

        documents=[text],

        metadatas=[{
            "title": chunk["title"],
            "source": chunk["source"]
        }]
    )


    if idx % 50 == 0:
        print(
            f"{idx}/{len(chunks)}"
        )



print("Done")