import json
import urllib.request

URL = "http://localhost:11434/api/generate"


def ask(prompt, num_ctx=4096):
    body = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "options": {"num_ctx": num_ctx, "temperature": 0},
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)


def show(label, text, num_ctx=4096):
    reply = ask(text, num_ctx)
    print(f"--- {label}")
    print(f"characters: {len(text)}")
    print(f"input tokens: {reply.get('prompt_eval_count')}")
    print(f"output tokens: {reply.get('eval_count')}")
    print(reply["response"].strip()[:200])


show("short", "Explain a Kubernetes pod in one sentence.")

filler = "The build stage finished without any problems. " * 100
long_prompt = "The release code is BLUE-42.\n" + filler + "\nWhat is the release code?"

show("large window", long_prompt, num_ctx=4096)
show("small window", long_prompt, num_ctx=256)

code_at_end = filler + "\nThe release code is BLUE-44.\nWhat is the release code?"

show("code at end, large window", code_at_end, num_ctx=4096)
show("code at end, small window", code_at_end, num_ctx=256)
