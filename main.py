#!/usr/bin/env python3
"""Fortune Cookie for the Liquidated Trader — one original line, at most 20 words."""

LINE = "This cookie foresaw your liquidation; it also foresees you laughing about it by breakfast."

def verify_output():
    """Read the entry back as bytes and confirm it is exactly LINE."""
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt does not match LINE"
    assert 1 <= len(LINE) <= 160, "line exceeds the 160-character gate"
    assert len(LINE.split()) <= 20, "line exceeds the 20-word limit"
    return data

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()
    print(LINE)

if __name__ == "__main__":
    main()
