import requests
from bs4 import BeautifulSoup
import json
import os
from urllib.parse import urljoin


BASE_URL = "https://laravel.com/docs/12.x"


visited = set()
pages = []


def clean_text(soup):

    for tag in soup([
        "script",
        "style",
        "nav",
        "footer"
    ]):
        tag.decompose()


    return soup.get_text(
        separator="\n",
        strip=True
    )


def crawl(url):

    if url in visited:
        return

    visited.add(url)

    print("Crawling:", url)


    response = requests.get(url)


    if response.status_code != 200:
        return


    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )


    content = clean_text(soup)


    title = soup.title.text if soup.title else ""


    pages.append({
        "title": title,
        "url": url,
        "content": content
    })


    links = soup.find_all("a")


    for link in links:

        href = link.get("href")


        if not href:
            continue


        full_url = urljoin(
            BASE_URL,
            href
        )


        # فقط docs خود لاراول
        if (
            full_url.startswith(BASE_URL)
            and "#" not in full_url
        ):

            crawl(full_url)



crawl(BASE_URL)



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


with open(
    os.path.join(save_path,"laravel_docs.json"),
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        pages,
        f,
        ensure_ascii=False,
        indent=4
    )


print(
    f"Saved {len(pages)} pages"
)