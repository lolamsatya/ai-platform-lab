import json
import os
import sys
import urllib.error
import urllib.request

URL = "https://api.anthropic.com/v1/messages"
MODEL = "claude-haiku-5-5"

key = os.environ.get("ANTHROPIC_API_KEY")
if not key:
    print("ANTHROPIC_API_KEY is not set", file=sys.stderr)
    sys.exit(2)

question = " ".join(sys.argv[1:]) or "What is a Kubernetes deployment?"

body = {
    "model": MODEL,
    "max_tokens": 1000,
    "system": "You are a DevOps assistant. Answer in two sentences or fewer.",
    "messages": [{"role": "user", "content": question}],
}
request = urllib.request.Request(
    URL,
    data=json.dumps(body).encode(),
    headers={
        "content-type": "application/json",
        "x-api-key": key,
        "anthropic-version": "2023-06-01",
    },
)

try:
    with urllib.request.urlopen(request, timeout=60) as response:
        reply = json.load(response)
except urllib.error.HTTPError as error:
    print(f"API error {error.code}: {error.read().decode()}", file=sys.stderr)
    sys.exit(1)
except urllib.error.URLError as error:
    print(f"Could not reach the API: {error.reason}", file=sys.stderr)
    sys.exit(2)

for block in reply["content"]:
    if block["type"] == "text":
        print(block["text"])

usage = reply["usage"]
print(f"[input tokens: {usage['input_tokens']}, output tokens: {usage['output_tokens']}, stop: {reply['stop_reason']}]")