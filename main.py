"""Print the one-line out-of-office auto-reply and save it as the entry."""

import os

LINE = (
    "Out until Monday. Urgent: my backup. Very urgent: their backup. "
    "If they're out too, we're not a company anymore — "
    "just a group chat with a logo."
)


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
