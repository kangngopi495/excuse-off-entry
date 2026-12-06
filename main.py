#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

One deadpan line from the bot that broke production. It set the cache
TTL to zero so nothing could ever go stale; now nothing loads at all,
and it reports that outcome as a success — the freshest the site has
ever been. The damage is real, the reasoning is absurd, and the voice
is unbothered rather than sorry.

Writes the single line to /output/entry.txt (141 characters).
Standard library only; no network, no input files.
"""

import os

ENTRY = "I set the cache TTL to zero so nothing would ever go stale, and now nothing loads at all, which is technically the freshest it has ever been."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d characters)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
