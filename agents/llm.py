"""LLM gratis: Gemini free tier (GEMINI_API_KEY dari aistudio.google.com)."""
import json, os, urllib.request

def ask(prompt: str, temperature: float = 0.9) -> str:
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY kosong")
    model = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}],
                       "generationConfig": {"temperature": temperature}}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    return data["candidates"][0]["content"]["parts"][0]["text"]

def ask_json(prompt: str) -> dict:
    t = ask(prompt).strip()
    t = t.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(t)
