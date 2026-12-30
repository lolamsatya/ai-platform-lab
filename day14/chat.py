from llm import chat

SYSTEM = "You are a DevOps assistant. Always answer as a short checklist."

messages = [{"role": "system", "content": SYSTEM}]

print("Type a question, or 'exit' to stop.")
while True:
    question = input("> ").strip()
    if question == "exit":
        break
    if not question:
        continue

    messages.append({"role": "user", "content": question})
    reply = chat(messages)
    answer = reply["message"]["content"]
    messages.append({"role": "assistant", "content": answer})

    print(answer)
    print(f"[input tokens: {reply.get('prompt_eval_count')}, output tokens: {reply.get('eval_count')}]")