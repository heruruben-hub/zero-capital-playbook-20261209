#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook entry generator."""
import os

ENTRY = """0-3h FIND: Upwork/Fiverr search "Zapier broken","manual spreadsheet". Buyer: Shopify seller, 10-50 orders/day, copy-pasting to Sheets. Offer Shopify->Sheet+Slack alerts, $149, 24h, pay when live. DM: "Orders still manual? I'll automate it in 24h, $149 on delivery. Want a 6h demo?"
"""
ENTRY += """3-10h BUILD: Claude/Cursor + Make.com free webhook->Sheets+Slack. Deliver live flow, template copy, 3-min Loom; demo before payment.
10-30h SELL: DM 40 owners from 3-star Shopify app reviews; post r/shopify, Indie Hackers, X. "Built this for a store like yours [Loom]. Yours $149, live tomorrow, pay after. Reply YES." Close 2=$298.
30-55h UPSELL buyers: abandoned-checkout WhatsApp (Twilio trial), $99. "Add WhatsApp recovery $99? Live today, pay when first message sends." Close 1; total $397.
55-72h PRODUCTIZE: Gumroad template $49; repost result in same communities; DM non-buyers "DIY version $49, 20-min setup: [link]". 3 sales=$147. Total $544, $0 spent, paid on delivery."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
