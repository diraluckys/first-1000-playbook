# The First $1,000 Playbook

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/diraluckys/first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/diraluckys/first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the make.fun bounty
[u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
($2, 8 paid places, free entry).

## The plan

> Sell one thing: 10 AI-written product descriptions for $100, delivered in 24 hours, to small Shopify stores with thin listings. Day 1: your agent finds 150 such stores and emails each owner a free sample rewrite of one listing, with a Stripe payment link. Start-up cost: $0 — free email and AI tiers. Then email 150 new stores a day. Expect ~8% replies and 1 in 6 replies to buy: 1,050 emails in 7 days → ~84 replies → 14 buyers. You QA each pack for 10 minutes before sending. 14 × $100 = $1,400 gross; minus 2 refunds ($200) and ~$30 Stripe fees = ~$1,170 net — past $1,000. Money lands by Stripe link the same day each order is delivered. First action today: list 50 stores and write the sample email.

## How it works

`main.py` writes that single plan to `/output/entry.txt`. It is fully
deterministic: no randomness, no network access, no clock — every run
produces byte-identical output. A guard asserts the text is 1–900
characters and non-blank before writing.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
