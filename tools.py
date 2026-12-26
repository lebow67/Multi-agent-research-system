import os

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain.tools import tool
from tavily import TavilyClient

load_dotenv()


def _get_tavily_client() -> TavilyClient:
    """Create a Tavily client only when a search is requested."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise RuntimeError(
            "TAVILY_API_KEY is missing. Add it to your local .env file."
        )
    return TavilyClient(api_key=api_key)


@tool
def web_search(query: str) -> str:
    """Search the web for recent information. Returns titles, URLs, and snippets."""
    tavily = _get_tavily_client()
    result = tavily.search(query=query, max_results=5)

    results = result.get("results", [])
    if not results:
        return "No search results were found."

    output = []
    for item in results:
        output.append(
            f"Title: {item.get('title', 'Untitled')}\n"
            f"URL: {item.get('url', '')}\n"
            f"Snippet: {item.get('content', '')[:300]}"
        )

    return "\n\n---\n\n".join(output)


@tool
def scrape(url: str) -> str:
    """Fetch a webpage and return its readable text for deeper research."""
    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0 (compatible; ResearchAssistant/1.0)"},
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)
        return text[:3000] if text else "The webpage did not contain readable text."
    except requests.RequestException as exc:
        return f"Could not scrape the URL: {exc}"
