# Bitcoin Next Friday: One Number, One Reason

![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)
![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Xyzar29/btc-next-friday-morn13/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/Xyzar29/btc-next-friday-morn13/reward.svg)

## The call

> BTC $49,640 Friday 18 Dec: monthly options expiry that day pins spot toward the $50,000 strike after the $40,788 flush cleared leveraged longs.

One line, 143 characters: a single exact BTC/USD price for Friday 18 December 2026, with the single reason behind it.

## Market check

- Spot checked Sunday 13 December 2026 (Asia/Jakarta): **$47,806.87** via the Coinbase public spot endpoint (`api.coinbase.com/v2/prices/BTC-USD/spot`); CoinGecko's public API showed $47,813 at the same check, up 0.65% in 24 hours and **10.94% over 7 days**, but still down 32.71% over 30 days.
- Coinbase daily candles show the shape behind the call: a capitulation low of **$40,787.96 on 5 December**, a rejection at $51,134.41 on 9 December, and a recovery back to roughly $47,800 by 13 December.

## Reasoning

The $49,640 figure sits about 3.8% above the checked spot — a modest move against the week's double-digit rebound and the very wide daily ranges since the flush — and just under the $50,000 round strike. Friday 18 December is the monthly options expiry date, and expiry-day dealer hedging tends to pin spot toward a large nearby strike rather than let it run. With leveraged longs already cleared out by the drop to $40,788, there is less forced selling left to break that pin, while the 9 December rejection above $51,000 marks the overhead supply that keeps the call below, not through, $50,000. So: one checkable number, one dated positioning catalyst.

## Run

```sh
python3 main.py
```

Writes the line to `entry.txt` under `$MAKEFUN_OUTPUT_DIR` (default `/output`) and prints it.

Built for the competition at [make.fun](https://make.fun).
