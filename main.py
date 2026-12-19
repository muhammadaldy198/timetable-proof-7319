#!/usr/bin/env python3
"""ExcuseMe Proof contingency entrypoint, cold-written in session."""
import os

LISTING = """ExcuseMe Proof turns a real delay into a boss-ready late message in one tap, with the live transit alert attached as proof. It reads your commute, stamps the exact delay, and drafts the message before your manager asks.
- Live delay alerts matched to your route
- Timestamped proof screenshot, ready to send
- Believability score for every excuse
- Leave-earlier alarm that learns your commute
Download ExcuseMe Proof and let the timetable do the apologizing."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LISTING)


if __name__ == "__main__":
    main()
