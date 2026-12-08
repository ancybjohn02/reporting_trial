
def calculate_behavior(
    membership_metrics,
    sales_metrics
):
    rows = []

    active_members = membership_metrics.get(
        "active_members"
    )

    loyalty_transactions = sales_metrics.get(
        "loyalty_transactions"
    )

    loyalty_sales = sales_metrics.get(
        "loyalty_sales"
    )

    # Average frequency
    average_frequency = (
        loyalty_transactions / active_members
        if active_members not in (None, 0)
        else None
    )

    rows.append({
        "Section": "Customer Behavior",
        "KPI": "Average Frequency",
        "Value": average_frequency,
        "Source": "Punchh Checkin Data",
        "Status": (
            "Available" if average_frequency is not None
            else "Not calculable"
        ),
        "Calculation/Notes": (
            "Loyalty Transactions / Monthly Active Members."
        )
    })

    # Loyalty average check
    average_check = (
        loyalty_sales / loyalty_transactions
        if loyalty_transactions not in (None, 0)
        else None
    )

    rows.append({
        "Section": "Customer Behavior",
        "KPI": "Loyalty Average Check",
        "Value": average_check,
        "Source": "Punchh Checkin Data",
        "Status": (
            "Available" if average_check is not None
            else "Not calculable"
        ),
        "Calculation/Notes": (
            "Loyalty Sales / Loyalty Transactions."
        )
    })

    return rows
