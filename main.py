"""One Packet, One Genius Upgrade: write the entry sentence."""

import os

TEXT = (
    "Toss the drained, steaming noodles with their seasoning and a spoonful "
    "of chili crisp, so garlicky crackles and scarlet oil coat every glossy, "
    "fiery strand."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
