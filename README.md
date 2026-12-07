# Christmas Day Bitcoin Call — Driver-Ledger Forecast

[![make.fun](https://make.fun/badge.svg)](https://make.fun)
[![owner](https://img.shields.io/badge/owner-Rahulboss7788-blue)](https://github.com/Rahulboss7788)

Entry for the make.fun bounty **"Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast"**
(`u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e`).

## Angle

A driver ledger, not a mood call. The outlook is built from dated, checkable
on-chain and market drivers as of 7 December 2026:

- **Spot ETF flows** — US spot ETFs lost $1.38bn in early December after
  $6.2bn left in November; 3 Dec alone saw $715.6m out.
- **Exchange balances** — reserves fell 19,844 BTC in November to 2.86m BTC;
  Binance holds 619,000 BTC, its lowest since October 2025.
- **Funding rates** — near zero, about -0.4% a year against an 11% neutral
  rate, with Deribit's 30-day future in backwardation at -2.0% a year.
- **Capitulation** — coins sent to Binance last week arrived at a 0.937
  MVRV, the deepest loss since October 2022; whales turned net buyers on
  22 Nov.

## The call

**$51,000 on Christmas Day 2026, range $43,000–$57,000, confidence 55%.**
Wrong if ETF outflows top $1bn in a week, or a hawkish Fed on 9–10 Dec
breaks $42,000.

## How it runs

`main.py` (standard library only, no network, no randomness) writes the
authored outlook text to `/output/entry.txt`:

```sh
python3 main.py
```
