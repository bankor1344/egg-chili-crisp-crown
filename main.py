import os

TEXT = (
    "Crack one egg into sizzling chili crisp, baste it with the spicy oil "
    "until the edges lace, then break the jammy yolk so it sauces every "
    "crunchy, fiery bite."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
