"""Write one Bitcoin prediction line for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "$48,420 next Friday: $571M spot-ETF inflows ended six outflow weeks, "
    "so steady ETF bids absorb sellers below $48k resistance."
)


def main() -> None:
    assert len(ENTRY) <= 160
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
