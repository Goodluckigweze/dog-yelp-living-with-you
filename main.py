"""Five Stars for the Pat-Pat.

Your Dog's One-Line Yelp Review of Living With You.

Writes one line, at most 199 characters, to /output/entry.txt
(falling back to ./entry.txt when /output is not available):

One star for Dad: 'No dogs on the bed.' Five stars for the 11pm pat-pat: twice means invite, so I take his pillow and leave him the cold side.
"""

import os

LINE = (
    "One star for Dad: 'No dogs on the bed.' Five stars for the 11pm "
    "pat-pat: twice means invite, so I take his pillow and leave him "
    "the cold side."
)


def main() -> None:
    assert len(LINE) <= 199, len(LINE)
    assert len(LINE.encode("utf-8")) <= 199, len(LINE.encode("utf-8"))
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes -> {path}")


if __name__ == "__main__":
    main()
