import json
import os


BASE_DIR = os.path.dirname(
    os.path.dirname(__file__)
)


input_file = os.path.join(
    BASE_DIR,
    "data",
    "raw",
    "laravel_docs.json"
)


print("Reading:", input_file)



with open(
    input_file,
    encoding="utf-8"
) as f:

    pages = json.load(f)



chunks = []


for page in pages:

    text = page["content"]

    size = 500


    for i in range(0, len(text), size):

        chunk = text[i:i+size]


        chunks.append({

            "text": chunk,

            "source": page["url"],

            "title": page["title"]

        })



print(
    "Chunks:",
    len(chunks)
)



output_dir = os.path.join(
    BASE_DIR,
    "data",
    "processed"
)


os.makedirs(
    output_dir,
    exist_ok=True
)


output_file = os.path.join(
    output_dir,
    "chunks.json"
)



with open(
    output_file,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        chunks,
        f,
        ensure_ascii=False,
        indent=4
    )


print(
    "Saved:",
    output_file
)