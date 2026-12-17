import os
import time
from dotenv import load_dotenv
from hindsight_client import Hindsight
load_dotenv()

hs = Hindsight(base_url=os.getenv("HINDSIGHT_URL"), api_key=os.getenv("HINDSIGHT_API_KEY"))

CUSTOMERS = {
    "priya": [
        "Ticket #4821 (Mar 3): Priya Nair, CTO at Finlytics (Pro plan, AWS ap-south-1, Postgres 14). "
        "API returns 504 timeouts during peak hours. Support suggested raising client timeout to 30s. Did not help.",
        "Ticket #4833 (Mar 5): Priya says this is the third time she has reported the 504s. Frustrated and "
        "threatened to churn. Increasing connection pool size to 50 reduced errors by 60% but not fully.",
        "Ticket #4902 (Mar 12): Priya prefers short technical replies with config snippets and no marketing fluff. "
        "She asked for a status-page subscription for her team.",
    ],
    "rahul": [
        "Ticket #5010 (Apr 1): Rahul Mehta, ops lead at ShipFast (Starter plan). Webhook deliveries failing "
        "with signature mismatch. Root cause: he was parsing the body before verifying the HMAC. Fixed.",
        "Ticket #5044 (Apr 9): Rahul is not technical on APIs. He prefers step-by-step instructions with screenshots.",
    ],
    "ananya": [
        "Ticket #5120 (Apr 15): Ananya Rao, finance manager at Bluepeak (Enterprise plan). Invoice shows "
        "double GST charge. Billing team issued credit note CN-2291. Customer is polite and wants email confirmations.",
    ],
}

PLAYBOOK = [
    "Resolution: 504 timeouts at peak on Postgres-backed accounts were resolved by enabling PgBouncer "
    "transaction pooling and raising max_connections. Worked for 4 of 5 accounts.",
    "Resolution: webhook signature mismatch is almost always caused by parsing JSON before HMAC verification. "
    "Verify against the raw request body.",
    "Resolution: duplicate GST on invoices should be escalated to billing with the invoice ID. "
    "A credit note is issued within 24 hours.",
]

for cid, items in CUSTOMERS.items():
    hs.retain_batch(
        bank_id=f"v2-cust-{cid}",
        items=[{"content": c, "context": "support ticket"} for c in items],
        document_id=f"history-{cid}",
        retain_async=False,
    )
    print(f"Seeded v2-cust-{cid}")

hs.retain_batch(
    bank_id="v2-playbook",
    items=[{"content": p, "context": "resolution"} for p in PLAYBOOK],
    document_id="playbook-v1",
    retain_async=False,
)
print("Seeded v2-playbook")

time.sleep(5)
res = hs.recall(bank_id="v2-cust-priya", query="What problems has Priya had?")
for r in res.results:
    print("-", r.text)