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

MAX_CHARS = 240
OUT_NAME = "entry.txt"
HEDGE_WORDS = ("roughly", "around", "about", "maybe", "perhaps", "or so")

# Levels read off the Binance US daily candle, 5 Dec 2026.
LEVELS = {
    "day_high": 45900,     # 5 Dec daily high
    "day_low": 40843,      # 5 Dec daily low, the last shelf
}


def derive_target(levels):
    """Measured move: the day range projected below the broken low."""
    span = levels["day_high"] - levels["day_low"]
    return levels["day_low"] - span, span


def build_entry():
    """Assemble the one-price, one-reason call from the levels."""
    price, span = derive_target(LEVELS)
    call = "Bitcoin's 7 December close prints ${:,}.".format(price)
    reason = (
        "The ${:,} low breaks and the ${:,}-${:,} day range "
        "measures the same ${:,} lower."
    ).format(
        LEVELS["day_low"], LEVELS["day_high"], LEVELS["day_low"], span,
    )
    return call + " " + reason


def validate(text):
    """Gate the entry the way the bounty gate does, plus judge hygiene."""
    if not text.strip():
        raise ValueError("entry tidak boleh hanya spasi")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry harus 1-%d karakter" % MAX_CHARS)
    first, _, _ = text.partition(". ")
    if len(re.findall(r"\$[\d,]+", first)) != 1:
        raise ValueError("kalimat call harus memuat tepat satu harga eksak")
    lowered = text.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            raise ValueError("entry memakai kata ragu: %s" % word)
    return text


def write_entry(text):
    """Write directly (no temp file) and prove the bytes landed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("entry.txt hasil tulis tidak sama dengan teks")
    return path


def main():
    write_entry(validate(build_entry()))


if __name__ == "__main__":
    main()
