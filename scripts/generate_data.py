import pandas as pd
import random
from datetime import datetime, timedelta


def generate_fake_invoices(n=500):
    clients = ["Amazon", "Google", "Netflix", "Microsoft", "Tesla",
               "Apple", "Meta", "Samsung", "IBM", "Intel"]

    statuses = ["Paid", "Unpaid"]

    start_date = datetime(2025, 1, 1)

    invoices = []

    for i in range(1, n + 1):
        client = random.choice(clients)
        amount = round(random.uniform(500, 20000), 2)
        status = random.choices(statuses, weights=[0.75, 0.25])[0]

        # Random date within 90 days
        random_days = random.randint(0, 90)
        date = start_date + timedelta(days=random_days)

        invoices.append({
            "invoice_id": i,
            "client": client,
            "amount": amount,
            "status": status,
            "date": date.strftime("%Y-%m-%d")
        })

    df = pd.DataFrame(invoices)

    # Save to raw folder
    df.to_csv("data/raw/invoices.csv", index=False)

    print(f"✅ Generated {n} fake invoices into data/raw/invoices.csv")


if __name__ == "__main__":
    generate_fake_invoices()
