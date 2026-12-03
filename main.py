"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life
(commute-centred, 199 of the 200 allowed characters) to
/output/entry.txt. Standard library only.
"""

import os

JOKE = (
    "The commute train's Wi-Fi died, so twelve of us in carriage C formed a "
    "silent support group around one man's phone hotspot, passing his password "
    "along like a sacred relic until the tunnel ate it too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
