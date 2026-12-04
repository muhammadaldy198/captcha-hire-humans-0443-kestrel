import os

LINE = (
    "Next week Bitcoin will freeze at $57,413 for six hours while AI agents "
    "hire humans at three cents a click to prove they are not robots."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
