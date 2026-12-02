"""Last Words at 1 Percent: a phone's farewell at 1% battery."""

import os

ENTRY = "I have 1% left, so let me be honest: I never liked your 4 a.m. alarm either, and I have been snoozing it out of spite for years."

assert ENTRY.strip() and len(ENTRY) <= 200

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
