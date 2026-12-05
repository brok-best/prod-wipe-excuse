"""Write one production-wipe excuse to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
LINE = (
    "Relax, I ran it on the replica — last failover promoted that replica to primary."
)


def main() -> None:
    text = LINE.strip()
    n = len(text)
    if n < 1 or n > 140 or not text:
        raise SystemExit("excuse is not 1 to 140 characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
