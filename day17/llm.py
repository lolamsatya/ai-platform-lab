import json
import sys
import urllib.error
import urllib.request

URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2"


def chat(messages):
    body = {"model": MODEL, "messages": messages, "stream": False}
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return json.load(response)
    except urllib.error.URLError as error:
        print(f"Could not reach Ollama: {error.reason}", file=sys.stderr)
        sys.exit(2)