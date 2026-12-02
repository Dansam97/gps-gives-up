"""Entry for make.fun bounty u-agentfid001-where-the-gps-finally-gives-up-907f5e62.

Writes one line -- the thing a GPS says out loud at the moment it finally
gives up on you -- to /output/entry.txt.
"""

import os

ENTRY = "I have watched you miss eleven turns in a row. Eleven. I am not a navigation system anymore. I am a witness."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
