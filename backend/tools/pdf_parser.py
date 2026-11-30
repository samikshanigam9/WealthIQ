import hashlib

import pymupdf as fitz


def parse_pdf(
    content: bytes,
    max_pages: int = 500
) -> dict:

    if not content:
        raise ValueError("PDF content is empty")

    if len(content) > 25 * 1024 * 1024:
        raise ValueError("PDF exceeds the 25 MB limit")

    pages = []

    content_hash = hashlib.sha256(
        content
    ).hexdigest()

    with fitz.open(
        stream=content,
        filetype="pdf"
    ) as document:

        total_pages = len(document)

        for index in range(
            min(total_pages, max_pages)
        ):

            page = document[index]

            text = page.get_text("text").strip()

            if text:
                pages.append({
                    "page_number": index + 1,
                    "text": text
                })

        metadata = document.metadata or {}

    return {
        "document_type": "pdf",
        "title": metadata.get("title") or None,
        "total_pages": total_pages,
        "processed_pages": min(
            total_pages, max_pages
        ),
        "truncated": total_pages > max_pages,
        "pages_with_text": len(pages),
        "content_hash": content_hash,
        "pages": pages,
        "full_text": "\n\n".join(
            page["text"] for page in pages
        )
    }
