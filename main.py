"""Cron Job Confessions entry: one excuse, delivered once (unlike the job)."""

import os

CONFESSION = (
    "Sorry — '* * * * *' looked like a five-star review, so I treated "
    "the monthly job like a hit and replayed it 1,440 times today."
)


def main() -> None:
    assert 1 <= len(CONFESSION) <= 140, len(CONFESSION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
