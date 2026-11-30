import ipaddress
import socket

from urllib.parse import urlsplit

import httpx

from backend.config import settings
from backend.tools.pdf_parser import parse_pdf
from backend.tools.html_parser import parse_html


MAX_DOCUMENT_BYTES = 25 * 1024 * 1024


APPROVED_HOSTS = {
    "sebi.gov.in",
    "nseindia.com",
    "nsearchives.nseindia.com",
    "bseindia.com",
    "granulesindia.com",
    "pvrinox.com",
    "economictimes.indiatimes.com",
    "moneycontrol.com"
}


def validate_url(
    url: str,
    approved_hosts: set[str] | None = None
):

    parsed = urlsplit(url)

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS URLs are supported")

    if parsed.username or parsed.password:
        raise ValueError("URL credentials are not allowed")

    hostname = parsed.hostname

    if not hostname:
        raise ValueError("Invalid URL")

    if parsed.port not in (None, 443):
        raise ValueError("Unsupported port")

    hosts = APPROVED_HOSTS | (approved_hosts or set())

    if not any(
        hostname == host
        or hostname.endswith("." + host)
        for host in hosts
    ):
        raise ValueError("Document host is not approved")

    addresses = socket.getaddrinfo(
        hostname,
        443,
        type=socket.SOCK_STREAM
    )

    for address in addresses:

        ip = ipaddress.ip_address(address[4][0])

        if not ip.is_global:
            raise ValueError("Non-public address blocked")


def fetch_document(
    url: str,
    approved_hosts: set[str] | None = None
) -> dict:

    validate_url(url, approved_hosts)

    with httpx.Client(
        timeout=settings.REQUEST_TIMEOUT_SECONDS,
        follow_redirects=False,
        trust_env=False,
        headers={
            "User-Agent": "WealthIQ-Research/1.0"
        }
    ) as client:

        with client.stream("GET", url) as response:

            response.raise_for_status()

            content_type = response.headers.get(
                "content-type", ""
            ).lower()

            chunks = []
            total_size = 0

            for chunk in response.iter_bytes():

                total_size += len(chunk)

                if total_size > MAX_DOCUMENT_BYTES:
                    raise ValueError(
                        "Document exceeds size limit"
                    )

                chunks.append(chunk)

            content = b"".join(chunks)

    if content.startswith(b"%PDF-"):
        parsed = parse_pdf(content)

    elif "text/html" in content_type:
        parsed = parse_html(content)

    else:
        raise ValueError("Unsupported document type")

    parsed["source_url"] = url
    parsed["size_bytes"] = total_size

    return parsed
