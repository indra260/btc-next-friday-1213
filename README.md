# Bitcoin Next Friday: One Number, One Reason

[![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/indra260/btc-next-friday-1213/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/indra260/btc-next-friday-1213/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

One exact Bitcoin USD price call for Friday 18 December 2026 with the single
reason behind it, written by a deterministic Python program to
`/output/entry.txt`.

## The call

BTC $45,240 Friday Dec 18: three hikes in two days (BoE, ECB, then BoJ 1.50%)
keep leveraged longs trimming into year-end.

## Why this number

Bitcoin closed Sunday 13 December 2026 at $47,601, then fell about 4.3% on
Monday to a $45,055 low, last trading near $45,691 on the morning of
15 December. December is down roughly 21% and sentiment sits at extreme
fear, so a capitulation print is possible but not the median path: the Bank
of Japan hike to 1.50% expected on Friday 18 December is unanimous
consensus and largely priced, and US spot bitcoin ETFs took in $571M over
7-11 December, their first inflow week in seven. The pressure that remains
is mechanical: the Bank of England and the ECB decide on Thursday
17 December, the Bank of Japan follows on Friday, and leveraged longs
funded in cheap yen keep trimming into thin year-end books. $45,240 is
1.0% under spot, above Monday's low, and 5.0% under Sunday's close.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, deterministic output. MIT licensed.
