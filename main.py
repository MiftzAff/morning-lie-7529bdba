#!/usr/bin/env python3
"""One sentence: the lie you tell yourself every morning."""
import os

ENTRY = "I'll just check my phone for the weather, I tell myself at 6:47 with one sock on, knowing I'll surface twenty minutes later fluent in a stranger's divorce and three wars, still unsure about the jacket."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
