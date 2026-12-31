from llm import chat

LOG = """2026-01-10 10:00:01 INFO  api started
2026-01-10 10:02:13 WARN  db connection slow (2100 ms)
2026-01-10 10:03:40 ERROR db connection timeout
2026-01-10 10:03:41 ERROR request /orders failed with 500
2026-01-10 10:05:02 INFO  db connection restored"""

PROMPTS = {
    "vague": "Look at this.\n\n" + LOG,
    "clear": (
        "You are helping an on-call engineer.\n"
        "Read the log between <log> tags.\n"
        "Answer with exactly three lines:\n"
        "Problem: ...\n"
        "Likely cause: ...\n"
        "Next step: ...\n"
        "If the log does not show the cause, say 'unknown'.\n\n"
        "<log>\n" + LOG + "\n</log>"
    ),
}

for name, prompt in PROMPTS.items():
    reply = chat([{"role": "user", "content": prompt}])
    print(f"--- {name} ---")
    print(reply["message"]["content"])
    print(f"[input tokens: {reply.get('prompt_eval_count')}, output tokens: {reply.get('eval_count')}]\n")