import os
import feedparser
import requests

RSS_URLS = [url.strip() for url in os.environ["RSS_URL"].split(",") if url.strip()]
BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
KEYWORDS = ["wafer inventory", "production cuts", "nand flash", "dram supply"]
SEEN_FILE = "seen_links.txt"

if os.path.exists(SEEN_FILE):
    with open(SEEN_FILE, "r") as f:
        seen_links = set(f.read().splitlines())
else:
    seen_links = set()

new_seen = set(seen_links)

for rss_url in RSS_URLS:
    feed = feedparser.parse(rss_url)
    for entry in feed.entries:
        link = entry.get("link", "")
        if not link or link in seen_links:
            continue

        title = entry.get("title", "")
        summary = entry.get("summary", "")
        text_to_search = f"{title} {summary}".lower()

        matched = [kw for kw in KEYWORDS if kw in text_to_search]
        if matched:
            msg = f"🚨 Match ({', '.join(matched)})\n\n{title}\n{link}"
            api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
            requests.post(
                api_url,
                json={"chat_id": CHAT_ID, "text": msg}
            )

        new_seen.add(link)

with open(SEEN_FILE, "w") as f:
    f.write("\n".join(sorted(new_seen)))
