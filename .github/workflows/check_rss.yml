import os
import sys

import feedparser
import requests

RSS_URLS = [u.strip() for u in os.environ.get("RSS_URL", "").split(",") if u.strip()]
BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
CHAT_ID = os.environ.get("CHAT_ID", "")

# Override without editing code: set a KEYWORDS secret/variable, comma-separated.
DEFAULT_KEYWORDS = ["wafer inventory", "production cuts", "nand flash", "dram supply"]
KEYWORDS = [
    k.strip().lower()
    for k in os.environ.get("KEYWORDS", "").split(",")
    if k.strip()
] or DEFAULT_KEYWORDS

SEEN_FILE = "seen_links.txt"

if not (RSS_URLS and BOT_TOKEN and CHAT_ID):
    sys.exit("Missing RSS_URL, BOT_TOKEN or CHAT_ID. Check your repo secrets.")

seen_links = set()
if os.path.exists(SEEN_FILE):
    with open(SEEN_FILE, "r") as f:
        seen_links = {line.strip() for line in f if line.strip()}

new_seen = set(seen_links)


def send_telegram(text):
    resp = requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": text, "disable_web_page_preview": False},
        timeout=20,
    )
    if not resp.ok:
        print(f"Telegram error {resp.status_code}: {resp.text}")
    return resp.ok


for rss_url in RSS_URLS:
    # Some feeds block the default feedparser user agent
    feed = feedparser.parse(rss_url, agent="Mozilla/5.0 (rss-bot)")
    if not feed.entries:
        print(f"No entries from {rss_url} (bozo={feed.get('bozo')}, "
              f"error={feed.get('bozo_exception')}, status={feed.get('status')})")
        continue
    print(f"{rss_url}: {len(feed.entries)} entries")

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
            # Only mark as seen if the alert was actually delivered
            if send_telegram(msg):
                new_seen.add(link)
        else:
            new_seen.add(link)

with open(SEEN_FILE, "w") as f:
    f.write("\n".join(sorted(new_seen)) + "\n")
