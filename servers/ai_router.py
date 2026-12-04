import subprocess
from flask import Flask, jsonify, request

app = Flask(__name__)

SITES = {
    "chatgpt": "https://chatgpt.com/",
    "gemini": "https://gemini.google.com/app",
    "deepseek": "https://chat.deepseek.com/",
    "perplexity": "https://www.perplexity.ai/?login-new=false&login-source=oneTapHome",
    "grok": "https://grok.com/",
    "suno": "https://suno.com/discover",
    "instagram": "https://www.instagram.com/",
    "facebook": "https://www.facebook.com/",
    "tiktok": "https://www.tiktok.com/",
    "x": "https://x.com/",
    "twitch": "https://www.twitch.tv/",
    "trovo": "https://trovo.live/",
    "kick": "https://kick.com/",
    "youtube": "https://www.youtube.com/",
}

@app.get("/health")
def health():
    return jsonify({"status": "ok", "router": "ai-sites"})

@app.get("/sites")
def sites():
    return jsonify(SITES)

@app.post("/open")
def open_site():
    data = request.get_json(silent=True) or {}
    name = str(data.get("site", data.get("name", ""))).strip().lower()
    if name not in SITES:
        return jsonify({"opened": False, "error": "Unknown site", "available": sorted(SITES)}), 400

    url = SITES[name]
    try:
        process = subprocess.Popen(["cmd.exe", "/c", "start", "", url], shell=False, close_fds=True)
        return jsonify({"opened": True, "site": name, "url": url, "pid": process.pid})
    except Exception as error:
        return jsonify({"opened": False, "error": str(error)}), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8765, debug=False, use_reloader=False)
