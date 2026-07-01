from __future__ import annotations

from pathlib import Path
from typing import Optional

import requests
from bs4 import BeautifulSoup
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, HttpUrl

from core.analyzer import analyze

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="BountyScout Local AI", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


class AnalyzeRequest(BaseModel):
    url: Optional[str] = None
    text: Optional[str] = None


def fetch_page_text(url: str) -> str:
    """Fetch readable page text with a conservative timeout.

    DoraHacks pages may be rendered dynamically. If the response text is sparse,
    users can paste the hackathon description directly into the text field.
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
        )
    }
    response = requests.get(url, headers=headers, timeout=12)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.extract()
    return " ".join(soup.get_text(" ").split())


@app.get("/", response_class=HTMLResponse)
def home() -> FileResponse:
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.post("/api/analyze")
def analyze_opportunity(payload: AnalyzeRequest):
    raw_parts = []
    fetch_warning = None

    if payload.url:
        try:
            raw_parts.append(fetch_page_text(payload.url))
        except Exception as exc:  # noqa: BLE001 - return warning for hackathon MVP UX
            fetch_warning = f"Could not fetch URL automatically: {exc}. Paste page text as fallback."

    if payload.text:
        raw_parts.append(payload.text)

    raw_text = "\n".join(part for part in raw_parts if part).strip()
    if not raw_text:
        raw_text = payload.url or "Generic hackathon / bounty opportunity"

    result = analyze(raw_text=raw_text, url=payload.url)
    result["fetch_warning"] = fetch_warning
    return result


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
