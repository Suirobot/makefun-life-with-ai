import os

LINE = (
    "My wife and I stopped arguing and started asking our AI assistant "
    "— now we argue about whose prompt was biased."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
