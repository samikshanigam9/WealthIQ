import hashlib

from bs4 import BeautifulSoup


def parse_html(content: bytes) -> dict:

    if not content:
        raise ValueError("HTML content is empty")

    soup = BeautifulSoup(
        content,
        "html.parser"
    )

    title = (
        soup.title.get_text(strip=True)
        if soup.title
        else None
    )

    for tag in soup([
        "script",
        "style",
        "nav",
        "footer",
        "header",
        "iframe",
        "noscript"
    ]):
        tag.decompose()

    main_content = (
        soup.find("article")
        or soup.find("main")
        or soup.body
        or soup
    )

    text = main_content.get_text(
        separator="\n",
        strip=True
    )

    return {
        "document_type": "html",
        "title": title,
        "content_hash": hashlib.sha256(
            content
        ).hexdigest(),
        "full_text": text,
        "character_count": len(text)
    }
