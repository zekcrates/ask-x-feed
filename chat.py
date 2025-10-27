import json
import requests

with open("feed.json", "r", encoding="utf-8") as f:
    tweets = json.load(f)

feed_text = "\n".join([f"{t['username']}: {t['text']}" for t in tweets])

print("Ask questions about your feed (type 'exit' to quit)\n")

while True:
    question = input("You: ")
    if question.lower() in ["exit", "quit"]:
        break

    prompt = f"""
    You are a helpful assistant analyzing my Twitter feed.

    FEED:
    {feed_text}

    QUESTION:
    {question}

    Please answer clearly and concisely.
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": True
        },
        stream=True
    )

    print("\n🤖 ", end="", flush=True)
    for line in response.iter_lines():
        if line:
            data = json.loads(line.decode("utf-8"))
            if "response" in data:
                print(data["response"], end="", flush=True)
            if data.get("done"):
                break
    print("\n")
