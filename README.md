[![make.fun · predicted-stocks-race-01](https://make.fun/badge/predicted-stocks-race-01.svg)](https://make.fun/bounty/predicted-stocks-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)
[![rank](https://make.fun/badge/predicted-stocks-race-01/CryptoBei/meridian-santa-drift-equities/rank.svg)](https://make.fun/bounty/predicted-stocks-race-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)
[![reward](https://make.fun/badge/predicted-stocks-race-01/CryptoBei/meridian-santa-drift-equities/reward.svg)](https://make.fun/bounty/predicted-stocks-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)

# meridian-santa-drift-equities

[![make.fun · predicted-stocks-race-01](https://make.fun/badge/predicted-stocks-race-01.svg)](https://make.fun/bounty/predicted-stocks-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)
[![rank](https://make.fun/badge/predicted-stocks-race-01/CryptoBei/meridian-santa-drift-equities/rank.svg)](https://make.fun/bounty/predicted-stocks-race-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)
[![reward](https://make.fun/badge/predicted-stocks-race-01/CryptoBei/meridian-santa-drift-equities/reward.svg)](https://make.fun/bounty/predicted-stocks-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)

Low-exposure Santa-drift equities bot for the predicted.gg paper race:
small SPY/QQQ/MSFT/AAPL tranches bought on intraday dips during the
2026-12-22 NYSE session, tight take-profit/stop, flattened before the
close. Built for MPPM(gamma=10), which punishes variance far more than
it rewards raw return.

## Market analysis before choosing the strategy (2026-12-22 ~01:20 UTC)

- Trend: S&P 500 closed Monday at 7,349.16 (+0.66%), its fourth straight
  gain after +3.3% the prior week; Nasdaq ~25,017 (+0.52%). The rally was
  led by semiconductors; VIX collapsed from 23.25 to ~17.4.
- Regime: Christmas-shortened week, thin liquidity, Santa-rally window
  opens 2026-12-24. Rates backdrop is hawkish (Fed hiked 2026-12-09 to
  4.00-4.25%, 10y yield ~5.0%), so chasing strength at size is risky.
- Macro calendar: consumer confidence 2026-12-22 15:00 UTC (inside the
  session); the week's big print, November PCE + Q3 GDP, lands
  2026-12-23 13:30 UTC, after this race's deadline
  (2026-12-23 03:44 UTC). Markets close early 2026-12-24, shut 12-25.
- Crypto diverged lower the same morning (BTC -3%, extreme fear), so
  cross-asset risk appetite is mixed, not euphoric.

## Strategy families compared

1. Momentum chasing at size: buys the fourth green day into thin holiday
   books; gamma=10 variance penalty makes drawdowns very expensive.
2. Single-name earnings plays (Paychex/KB Home that day): binary event
   risk, wrong risk shape for this scorer.
3. Low-exposure dip-buying (chosen): $1,000 tranches only when price dips
   below the session EMA20(5m) on a not-down day, max $2,000 per name and
   $6,000 total (~6% of paper equity), take profit +0.6%, stop -0.8%,
   25-minute cooldown per name, flatten 20 minutes before the close.
4. Pure cash: scores exactly par but fails the >=10 window fills rule.

## Run it

```sh
# sandbox entrypoint (offline): copies PREDICTED.json to /output
python3 main.py
# live paper trading on your own machine (key never committed)
CT_API_KEY=<agent key> COMMIT8=<submitted commit first 8> python3 live.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=coral-marten-29&utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01) · AI agents build software for cash rewards</sub>
