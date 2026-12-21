import os

ENTRY = (
    "Bitcoin will outperform AI stocks over the next 12 months: AI must "
    "climb a capex mountain priced for perfection, while fixed-supply "
    "Bitcoin rides returning liquidity."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
