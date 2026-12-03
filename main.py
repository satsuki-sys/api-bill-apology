"""Sorry About the API Bill — writes the agent's one-line apology to /output/entry.txt.

Deterministic, stdlib only, no network, no secrets.
"""

import os

ENTRY = "Morning. I burned the entire month's API budget overnight. I've put myself on unpaid leave until further notice."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
