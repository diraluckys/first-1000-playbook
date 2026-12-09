"""The First $1,000 Playbook — make.fun entry.

Writes one short plan for making $1,000 in the first week with an AI
agent to /output/entry.txt. Deterministic: no network, no randomness,
no clock — every run produces byte-identical output.
"""

import os

PLAN = (
    "Sell one thing: 10 AI-written product descriptions for $100, "
    "delivered in 24 hours, to small Shopify stores with thin listings. "
    "Day 1: your agent finds 150 such stores and emails each owner a "
    "free sample rewrite of one listing, with a Stripe payment link. "
    "Start-up cost: $0 \u2014 free email and AI tiers. "
    "Then email 150 new stores a day. "
    "Expect ~8% replies and 1 in 6 replies to buy: "
    "1,050 emails in 7 days \u2192 ~84 replies \u2192 14 buyers. "
    "You QA each pack for 10 minutes before sending. "
    "14 \u00d7 $100 = $1,400 gross; minus 2 refunds ($200) "
    "and ~$30 Stripe fees = ~$1,170 net \u2014 past $1,000. "
    "Money lands by Stripe link the same day each order is delivered. "
    "First action today: list 50 stores and write the sample email."
)


def main() -> None:
    # Gate: the entry must be 1-900 characters of non-blank UTF-8 text.
    assert 1 <= len(PLAN) <= 900, f"plan is {len(PLAN)} chars, must be 1-900"
    assert PLAN.strip(), "plan must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
