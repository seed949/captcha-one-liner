#!/usr/bin/env python3
"""Write the funniest CAPTCHA one-liner: the machine speaks to the human.

Fake politeness first, then the machine grades the human, then the sting:
a human who scores 3 of 9 is impressive — for a toaster.
"""
import os

ENTRY = "Thank you for trying! You got 3 of 9 squares right. Impressive — for a toaster."

# The entry is one line, exactly 79 characters, with no trailing newline.
# Three beats in one breath: fake manners, a grade, then the toaster jab.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
