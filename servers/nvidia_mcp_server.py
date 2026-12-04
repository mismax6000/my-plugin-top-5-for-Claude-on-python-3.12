import os
import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("nvidia-ai")
api_key = os.getenv("NVIDIA_API_KEY", "")
base_url = os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1")

@mcp.tool()
def nvidia_status() -> dict:
    """Check whether NVIDIA API credentials are available."""
    return {
        "api_key_configured": bool(api_key),
        "base_url": base_url,
        "message": "Set NVIDIA_API_KEY as a user environment variable, then restart Claude Desktop." if not api_key else "NVIDIA API is configured.",
    }

@mcp.tool()
def ask_nvidia(prompt: str, model: str = "meta/llama-3.3-70b-instruct") -> dict:
    """Send a prompt to an NVIDIA-hosted AI model."""
    if not api_key:
        return {"error": "NVIDIA_API_KEY is missing"}

    response = requests.post(
        f"{base_url.rstrip('/')}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={"model": model, "messages": [{"role": "user", "content": prompt}], "temperature": 0.2, "max_tokens": 2048},
        timeout=120,
    )
    response.raise_for_status()
    payload = response.json()
    return {
        "model": payload.get("model", model),
        "content": payload["choices"][0]["message"]["content"],
        "usage": payload.get("usage", {}),
    }

if __name__ == "__main__":
    mcp.run()
