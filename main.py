"""Entry for the make.fun bounty "Funniest Loading Screen Tip for Real Life Wins".

Writes the one-line entry to <OUTPUT_DIR>/entry.txt.
The entry is 101 characters (18 words), inside the 1-160 gate and the 25-word limit.
"""

import os

# Chair-clothes percentage joke in second-person tip voice: the progress
# bar form itself carries the punchline (94% clean, 6% tomorrow's outfit).
TEXT = "Tip: the clothes on your chair are 94% clean, and the last 6% is tomorrow's outfit, already selected."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
