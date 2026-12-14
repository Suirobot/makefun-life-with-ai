import os

LINE = (
    "My wife and I don't argue anymore; we ask our AI assistant "
    "who's right, then argue about whose prompt was biased."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
