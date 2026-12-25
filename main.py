import os

ENTRY = (
    "In 2030, the self-checkout will call an attendant before I scan, "
    "and I'll apologise for a theft I was only thinking about."
)


def main():
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
