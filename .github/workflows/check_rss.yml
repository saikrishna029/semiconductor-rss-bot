name: Check Semiconductor RSS

on:
  schedule:
    - cron: '*/15 * * * *'
  workflow_dispatch:

permissions:
  contents: write

concurrency:
  group: rss-check
  cancel-in-progress: false

jobs:
  check-feed:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: pip install feedparser requests

      - name: Run RSS checker
        env:
          BOT_TOKEN: ${{ secrets.BOT_TOKEN }}
          CHAT_ID: ${{ secrets.CHAT_ID }}
          RSS_URL: ${{ secrets.RSS_URL }}
          KEYWORDS: ${{ vars.KEYWORDS }}
        run: python rss_bot.py

      - name: Save seen links
        run: |
          git config user.email "action@github.com"
          git config user.name "GitHub Action"
          git add seen_links.txt
          git commit -m "Update seen links" || exit 0
          git pull --rebase origin main
          git push origin main
