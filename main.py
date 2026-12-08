from pathlib import Path

PREDICTION = (
    "SOL 24h low: $55.42 — losing $58.80 flushes leveraged perp longs "
    "through the $56.50 stop shelf on thin 00:00 UTC funding-reset books."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
