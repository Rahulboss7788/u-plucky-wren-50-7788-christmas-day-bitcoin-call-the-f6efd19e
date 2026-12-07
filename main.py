"""Christmas Day Bitcoin Call entry.

Writes a single authored Bitcoin outlook (driver-ledger angle: spot ETF
flows, exchange balances, funding rates) to /output/entry.txt.

Deterministic, standard library only: no network, no file reads outside
this repository, no randomness. The text is fixed in this file.

Output contract (verified 2026-12-07): /output/entry.txt holds exactly 794
UTF-8 characters; two consecutive runs produce byte-identical output.
"""

import os

ENTRY_TEXT = (
    "Bitcoin is $46,600 on 7 Dec, down 21.8% on the week after a $42,000 low on 4 Dec. "
    "US spot ETFs lost $1.38bn in early December, after $6.2bn left in November; 3 Dec alone saw $715.6m out. "
    "Yet supply is tightening: exchange reserves fell 19,844 BTC in November to 2.86m BTC, and Binance holds 619,000 BTC, its lowest since October 2025. "
    "Leverage is clean: funding is near zero, -0.4% a year against an 11% neutral rate, and Deribit's 30-day future is in backwardation at -2.0% a year. "
    "Capitulation shows: coins sent to Binance last week arrived at a 0.937 MVRV, the deepest loss since October 2022, and whales turned net buyers on 22 Nov. "
    "Call: $51,000 on Christmas Day, range $43,000-$57,000, confidence 55%. "
    "Wrong if ETF outflows top $1bn in a week, or a hawkish Fed on 9-10 Dec breaks $42,000."
)


def main() -> None:
    text = ENTRY_TEXT
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 800, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(encoded)


if __name__ == "__main__":
    main()
