"""Funniest one-line text from a mom who just learned to text."""
import os

LINE = (
    "HI HONEY THIS IS MOM. I LEARNED TO TEXT. PLEASE CALL ME "
    "SO I CAN STOP TYPING. LOVE MOM"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
