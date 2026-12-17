
import memory


CUSTOMERS = {
    "priya": [
        (
            "profile",
            "Priya Nair is the CTO at Finlytics. "
            "She uses the Pro plan, AWS ap-south-1 and PostgreSQL 14."
        ),
        (
            "previous_issue",
            "Ticket #4821 (Mar 3): API requests returned 504 "
            "timeouts during peak hours."
        ),
        (
            "failed_solution",
            "Increasing the client timeout to 30 seconds "
            "did not solve Priya's 504 timeout issue."
        ),
        (
            "previous_issue",
            "Ticket #4833 (Mar 5): Priya reported the 504 issue "
            "for the third time. She was frustrated and threatened "
            "to leave the service."
        ),
        (
            "partial_solution",
            "Increasing the connection pool size to 50 reduced "
            "the errors by 60%, but did not completely resolve "
            "the issue. Do not describe this as a confirmed fix."
        ),
        (
            "preference",
            "Priya prefers short technical responses, configuration "
            "snippets and no unnecessary marketing language."
        ),
        (
            "preference",
            "Priya requested a status-page subscription for her team."
        ),
    ],

    "krishna": [
        (
            "profile",
            "Krishna Varma is the operations lead at ShipFast. "
            "He uses the Starter plan."
        ),
        (
            "previous_issue",
            "Ticket #5010 (Apr 1): Webhook deliveries failed "
            "because of a signature mismatch."
        ),
        (
            "successful_resolution",
            "The issue was caused by parsing the request body "
            "before HMAC verification. Verifying the raw request "
            "body fixed the issue."
        ),
        (
            "preference",
            "Krishna is not very technical with APIs. He prefers "
            "simple, step-by-step explanations and screenshots."
        ),
    ],

    "ananya": [
        (
            "profile",
            "Ananya Rao is a finance manager at Bluepeak. "
            "She uses the Enterprise plan."
        ),
        (
            "previous_issue",
            "Ticket #5120 (Apr 15): Ananya reported a double GST "
            "charge on her invoice."
        ),
        (
            "successful_resolution",
            "The billing team issued credit note CN-2291 "
            "for the duplicate GST charge."
        ),
        (
            "preference",
            "Ananya is polite and prefers email confirmations."
        ),
    ],
}


def seed_customers():
    print("\nSeeding customer memories...\n")

    for customer_id, entries in CUSTOMERS.items():

        existing = memory.get_memories(customer_id)

        # Avoid inserting duplicate sample histories.
        if existing:
            print(f"Skipping {customer_id}: memories already exist.")
            continue

        for category, content in entries:
            memory.add_memory(
                customer_id,
                content,
                category
            )

        print(
            f"Added {len(entries)} memories for {customer_id}."
        )


def seed_resolutions():
    print("\nSeeding confirmed resolutions...\n")

    resolutions = {
        "krishna": [
            (
                "Webhook signature mismatch",
                "Verify the HMAC signature using the raw request "
                "body before parsing the JSON."
            )
        ],

        "ananya": [
            (
                "Duplicate GST charge",
                "The billing team issued credit note CN-2291."
            )
        ],
    }

    for customer_id, fixes in resolutions.items():

        existing = memory.get_resolutions(customer_id)

        if existing:
            print(
                f"Skipping resolutions for {customer_id}: "
                "already present."
            )
            continue

        for issue, solution in fixes:
            memory.save_resolution(
                customer_id,
                issue,
                solution
            )

        print(f"Added confirmed resolutions for {customer_id}.")


def main():
    print("=" * 45)
    print("       RECALL CUSTOMER MEMORY SETUP")
    print("=" * 45)

    seed_customers()
    seed_resolutions()

    print("\nCustomer memory setup completed!")
    print("\nAvailable customer banks:")

    for customer_id in CUSTOMERS:
        count = len(memory.get_memories(customer_id))
        print(f"  {customer_id}: {count} memories")

    print("\nShared confirmed resolutions:")

    shared = memory.get_shared_resolutions()

    for item in shared:
        print(f"  - {item['issue']}")

    print("\nSQLite database is ready!")
    print("=" * 45)


if __name__ == "__main__":
    main()
