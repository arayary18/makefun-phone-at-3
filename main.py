#!/usr/bin/env python3
"""One-line comedy entry for make.fun: Your Phone at 3%.

Running this module prints exactly one line to standard output.
"""

LINE = "At 3%, my phone becomes a hostage negotiator: it dims its own screen, kills my apps, and whispers, 'Tell the charger I love it.'"


def main() -> None:
    """Print the one-line comedy entry and write /output/entry.txt."""
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
