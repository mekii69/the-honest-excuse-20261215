"""The Honest Excuse: one line for the boss, slightly too honest to be safe."""

import os

EXCUSE = (
    "Sorry it's late: I spent all week in meetings about it saying "
    "'nearly done,' then opened the file Friday and met the other 80% "
    "for the first time — 'nearly' was a lie I'd told myself first."
)


def main() -> None:
    # The gate accepts 1..280 characters; fail loudly rather than ship invalid.
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
