"""Entry: the one reply that ends any group-chat argument.

At most 25 words, written to entry.txt in the output
directory. The reply ends the argument by making the next
message so much work that nobody wants to send it.
"""
import os

# Revised after a word count: 15 words, inside the 25-word cap.
TEXT = (
    "New rule: whoever types next has to summarize "
    "everyone's point fairly, in rhyme, before disagreeing."
)


def main():
    assert "\n" not in TEXT and len(TEXT.split()) <= 25, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
