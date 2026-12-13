"""Write the phone battery's final verdict to entry.txt.

A battery on its last 3% spends its final charge betraying its owner:
opening Mom's unread texts so the read receipts land at 2:47 a.m.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Spending my last 3% opening Mom's 47 unread texts, "
    "so she sees you read them in bed at 2:47 a.m. You're wel—"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
