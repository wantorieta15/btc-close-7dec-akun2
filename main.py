"""Bitcoin Closing Price on 7 December - Akun 2 (@wantorieta15).

Writes one exact BTC/USD call for the Binance BTC/USDT daily close
on 7 December 2026 to /output/entry.txt: one price plus one sentence
of concrete reasoning. Stdlib only.

Market read, 5 Dec 2026 ~20:50 UTC (Binance US):
  - BTC $43,208, 24h -10.4%; day range $40,843-$45,900.
  - Crash leg: 2 Dec close $58,936 -> 5 Dec low $40,843.
  - The $40,843 low is the last shelf: the 4 Dec low $41,501
    already gave way to it, and the bounce off it is fading.
  - Day range $45,900-$40,843 = $5,057. A break of the low
    projects the same range lower: $40,843 - $5,057 = $35,786.

The call: $35,786, the measured move below the broken low.
"""

import os
import re

DAY_HIGH = 45900      # 5 Dec daily high
DAY_LOW = 40843        # 5 Dec daily low, the last shelf
MAX_CHARS = 240


def build_entry():
    """Return the one-price, one-reason call as a single text."""
    day_range = DAY_HIGH - DAY_LOW
    price = DAY_LOW - day_range
    return (
        "Bitcoin's 7 December close prints ${price:,}. "
        "The ${low:,} low breaks and the ${high:,}-${low:,} day range "
        "measures the same ${span:,} lower."
    ).format(price=price, low=DAY_LOW, high=DAY_HIGH, span=day_range)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry harus 1-%d karakter" % MAX_CHARS)
    if len(re.findall(r"\$[\d,]+", text)) < 1:
        raise ValueError("entry harus memuat satu harga eksak")
    if not text.strip():
        raise ValueError("entry tidak boleh hanya spasi")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
