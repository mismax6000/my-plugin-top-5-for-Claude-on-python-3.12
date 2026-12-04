import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ai-router")
ROUTER_URL = "http://127.0.0.1:8765"

@mcp.tool()
def ai_router_health() -> dict:
    """Check whether the local AI site router is running."""
    response = requests.get(f"{ROUTER_URL}/health", timeout=10)
    response.raise_for_status()
    return response.json()

@mcp.tool()
def ai_router_sites() -> dict:
    """Get all AI sites available through the local router."""
    response = requests.get(f"{ROUTER_URL}/sites", timeout=10)
    response.raise_for_status()
    return response.json()

@mcp.tool()
def open_ai_site(site: str) -> dict:
    """Open a site through the local router: chatgpt, gemini, deepseek, perplexity, grok, suno, instagram, facebook, tiktok, x, twitch, trovo, kick, or youtube."""
    response = requests.post(f"{ROUTER_URL}/open", json={"site": site.strip().lower()}, timeout=20)
    return {"status_code": response.status_code, "response": response.json()}

if __name__ == "__main__":
    mcp.run()
