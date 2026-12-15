"""Write the alarm clock's 5 a.m. text to /output/entry.txt."""

import os

ENTRY = "It's 5 a.m. At 2:13 you set me like a person with a future, and I'm here to collect."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
