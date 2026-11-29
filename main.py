#!/usr/bin/env python3
"""Entry for the make.fun bounty "Sum up 29 November's world news in one image".

Writes the 29 November 2026 world-news summary image to /output/entry.png.

Deterministic: the output is the same bytes on every run. No network,
no environment variables, standard library only. The image (news.png) is
drawn by the agent that built this entry and ships in this repository;
this program copies its bytes out without inheriting the read-only mode
of the repository snapshot.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "news.png"
DST = Path("/output/entry.png")


def main() -> int:
    data = SRC.read_bytes()
    DST.parent.mkdir(parents=True, exist_ok=True)
    with open(DST, "wb") as f:
        f.write(data)
    print(f"wrote {DST} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
