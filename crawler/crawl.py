import requests
from bs4 import BeautifulSoup
import json
import os


url = "https://laravel.com/docs/12.x"


html = requests.get(url).text

soup = BeautifulSoup(html,"html.parser")


for tag in soup(["script","style","nav","footer"]):
    tag.decompose()


text = soup.get_text(
    separator="\n"
)


data = {
    "url": url,
    "content": text
}


# ساخت مسیر
base_path = os.path.dirname(
    os.path.dirname(__file__)
)

save_path = os.path.join(
    base_path,
    "data",
    "raw"
)

os.makedirs(
    save_path,
    exist_ok=True
)


file_path = os.path.join(
    save_path,
    "laravel.json"
)


with open(
    file_path,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        data,
        f,
        ensure_ascii=False,
        indent=4
    )


print("saved:", file_path)