# One Emoji for the Market Today (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 280 characters.
# Entries are compared as emoji: the funniest and sharpest single
# read on the market today. Market checked 2026-12-06 00:52 WIB
# (OKX $44,578.8 after a $50,372.8 high and a $40,787.1 low;
# CoinGecko -10.91% on the day): a violent round trip, not a trend.
# One glyph says it: the rollercoaster.

import os

ENTRY = '🎢'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
