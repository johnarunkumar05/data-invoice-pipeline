import sqlite3
import pandas as pd
import os
import matplotlib.pyplot as plt


def run_queries():
    conn = sqlite3.connect("database.db")

    # Create reports folder if not exists
    os.makedirs("reports", exist_ok=True)

    # =====================================================
    # Report 1: Revenue by Client
    # =====================================================
    revenue_client_query = """
    SELECT c.client_name, SUM(i.amount) AS total_revenue
    FROM invoices i
    JOIN clients c ON i.client_id = c.client_id
    GROUP BY c.client_name
    """

    df_revenue_client = pd.read_sql_query(revenue_client_query, conn)
    df_revenue_client.to_csv("reports/revenue_by_client.csv", index=False)

    print("✅ Exported: reports/revenue_by_client.csv")

    # =====================================================
    # Report 2: Revenue Per Month
    # =====================================================
    revenue_month_query = """
    SELECT d.year, d.month, SUM(i.amount) AS monthly_revenue
    FROM invoices i
    JOIN dim_date d ON i.date_id = d.date_id
    GROUP BY d.year, d.month
    ORDER BY d.year, d.month
    """

    df_revenue_month = pd.read_sql_query(revenue_month_query, conn)
    df_revenue_month.to_csv("reports/revenue_per_month.csv", index=False)

    print("✅ Exported: reports/revenue_per_month.csv")

    # =====================================================
    # Report 3: Unpaid Invoices
    # =====================================================
    unpaid_query = """
    SELECT i.invoice_id,
           c.client_name,
           i.amount,
           d.full_date
    FROM invoices i
    JOIN clients c ON i.client_id = c.client_id
    JOIN dim_date d ON i.date_id = d.date_id
    WHERE i.status = 'Unpaid'
    """

    df_unpaid = pd.read_sql_query(unpaid_query, conn)
    df_unpaid.to_csv("reports/unpaid_invoices.csv", index=False)

    print("✅ Exported: reports/unpaid_invoices.csv")

    # =====================================================
    # 📊 Monthly Revenue Plot (Matplotlib)
    # =====================================================
    print("\n📊 Displaying Monthly Revenue Trend Plot...")

    # Create a readable label like "2025-01"
    df_revenue_month["month_label"] = (
        df_revenue_month["year"].astype(str)
        + "-"
        + df_revenue_month["month"].astype(str).str.zfill(2)
    )

    # Plot
    plt.figure(figsize=(8, 5))
    plt.plot(
        df_revenue_month["month_label"],
        df_revenue_month["monthly_revenue"],
        marker="o"
    )

    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.grid(True)

    plt.show()

    # =====================================================
    conn.close()
    print("\n🎉 All reports generated + plot displayed successfully!")
