"""Cat out-of-office line for a make.fun bounty.

The cat is not covering for anyone; the desk objects are the queue.
Revised after a local run: 146 chars, inside the 200 cap.
"""
import os

ENTRY = (
    "Out of office: my human is on vacation, I am asleep on their "
    "keyboard, and all urgent matters will be knocked off the desk "
    "in order of importance."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 200
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
