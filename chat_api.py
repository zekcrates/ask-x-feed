
import json
import os
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv()


api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError(" Missing GEMINI_API_KEY in .env file")

client = genai.configure(api_key=api_key)

def load_feed(filename="feed_100.json"):
    """Load Twitter feed from JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filename} not found. Run get_feed.py first.")
        exit(1)
    except json.JSONDecodeError:
        print(f"Error: {filename} is not valid JSON.")
        exit(1)

def format_feed(tweets):
    return "\n".join([f"{t['username']}: {t['text']}" for t in tweets])

def main():
    tweets = load_feed()
    feed_text = format_feed(tweets)
    
    print(f"oaded {len(tweets)} tweets from your feed\n")
    
    model = genai.GenerativeModel("gemini-2.0-flash")
    
    chat = model.start_chat(history=[
        {
            "role": "user",
            "parts": [f"Here is my Twitter feed. I'll ask questions about it:\n\n{feed_text}"]
        },
        {
            "role": "model",
            "parts": ["I've analyzed your Twitter feed. What would you like to know about it?"]
        }
    ])
    
    print("Ask questions about your Twitter feed (type 'exit' to quit)\n")
    
    while True:
        try:
            question = input("You: ").strip()
            
            if not question:
                continue
                
            if question.lower() in ["exit", "quit", "q"]:
                print("Goodbye!")
                break
            
            response = chat.send_message(question)
            print(f"\n🤖 {response.text}\n")
            
        except KeyboardInterrupt:
            print("\n\n Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}\n")

if __name__ == "__main__":
    main()