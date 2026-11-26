"""Entry for make.fun bounty "Sorry, I Heard That Wrong".
Entry text (v1): Sorry, I heard 'order 400 rubber ducks' when you said 'set a timer'. They arrive Tuesday. You're welcome?
Limit: 140 characters. No trailing newline is written.
"""
import os
ENTRY = "Sorry, I heard 'order 400 rubber ducks' when you said 'set a timer'. They arrive Tuesday. You're welcome?"
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
