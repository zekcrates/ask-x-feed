import json, time, random
from playwright.sync_api import sync_playwright

def get_feed_tweets(limit=100):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="twitter_state.json")
        page = context.new_page()

        print("Opening your feed...")
        page.goto("https://x.com/home", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector("article", timeout=60000)
        print("Feed loaded, collecting tweets...")

        collected, seen = [], set()

        while len(collected) < limit:
            tweets = page.locator("article").all()

            for t in tweets:
                try:
                    # Get username (starts with @)
                    username = t.locator('a[href^="/"][role="link"] div span:has-text("@")').inner_text()
                    # Get main tweet text
                    text_parts = t.locator('div[lang]').all_inner_texts()
                    text = " ".join([tp.strip() for tp in text_parts if tp.strip()])

                    if text and username:
                        key = f"{username}|{text[:40]}"
                        if key not in seen:
                            seen.add(key)
                            collected.append({
                                "username": username,
                                "text": text
                            })
                            print(f" {username}: {text[:50]}...")

                    if len(collected) >= limit:
                        break
                except Exception:
                    continue

            page.mouse.wheel(0, random.randint(1500, 2500))
            time.sleep(random.uniform(1.5, 3))

        with open("feed.json", "w", encoding="utf-8") as f:
            json.dump(collected[:limit], f, ensure_ascii=False, indent=2)

        print(f"\nSaved {len(collected[:limit])} tweets to feed.json")
        browser.close()

if __name__ == "__main__":
    get_feed_tweets()
