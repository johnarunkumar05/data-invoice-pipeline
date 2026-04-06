def validate_data(df):

    # Invoice IDs must be unique
    if not df["invoice_id"].is_unique:
        raise ValueError("❌ Duplicate invoice IDs found!")

    # Amount cannot be negative
    if (df["amount"] < 0).any():
        raise ValueError("❌ Negative invoice amount detected!")

    print("✅ Data Validation Passed!")
