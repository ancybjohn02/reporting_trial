
import pandas as pd

from config import (
    DASHBOARD_INPUTS,
    ASSUME_STORES_OPEN_EVERY_DAY
)
from membership import get_qualifying_checkins


def get_dashboard_value(kpi_name):
    """Get a manually entered dashboard value."""
    return DASHBOARD_INPUTS.get(
        kpi_name, {}
    ).get("value")


def get_dashboard_source(kpi_name):
    """Get the source description for a dashboard value."""
    return DASHBOARD_INPUTS.get(
        kpi_name, {}
    ).get("source", "Punchh Dashboard")


def calculate_sales(
    data,
    start_date,
    end_date
):
    rows = []

    # Get qualifying loyalty checkins
    qualifying = get_qualifying_checkins(
        data["checkin"],
        start_date,
        end_date
    )

    # Count each transaction once
    transaction_data = (
        qualifying.drop_duplicates(
            subset=["Transaction Number"]
        ).copy()
    )

    loyalty_transactions = (
        transaction_data["Transaction Number"].nunique()
    )

    # Loyalty sales
    transaction_data["Receipt amount"] = pd.to_numeric(
        transaction_data["Receipt amount"],
        errors="coerce"
    )

    loyalty_sales = transaction_data[
        ["Transaction Number", "Receipt amount"]
    ]["Receipt amount"].sum()

    # Dashboard values
    total_transactions = get_dashboard_value(
        "Total Transactions"
    )

    total_sales = get_dashboard_value(
        "Total Sales"
    )

    # Total transactions
    rows.append({
        "Section": "Sales",
        "KPI": "Total Transactions",
        "Value": total_transactions,
        "Source": get_dashboard_source("Total Transactions"),
        "Status": (
            "Available" if total_transactions is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Manually entered from Punchh Transaction Analytics. "
            "Represents all transactions, not only loyalty transactions."
        )
    })

    # Loyalty transactions
    rows.append({
        "Section": "Sales",
        "KPI": "Loyalty Transactions",
        "Value": loyalty_transactions,
        "Source": "Punchh Checkin Data",
        "Status": "Available",
        "Calculation/Notes": (
            "Distinct Transaction Number from qualifying loyalty "
            "checkins in the reporting period."
        )
    })

    # Loyalty transaction percentage
    loyalty_transaction_rate = (
        loyalty_transactions / float(total_transactions) * 100
        if total_transactions not in (None, 0)
        else None
    )

    rows.append({
        "Section": "Sales",
        "KPI": "% Loyalty Transactions",
        "Value": loyalty_transaction_rate,
        "Source": (
            "Punchh Checkin Data + "
            "Punchh Transaction Analytics"
        ),
        "Status": (
            "Available" if loyalty_transaction_rate is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Loyalty Transactions / Total Transactions x 100."
        )
    })

    # Total sales
    rows.append({
        "Section": "Sales",
        "KPI": "Total Sales",
        "Value": total_sales,
        "Source": get_dashboard_source("Total Sales"),
        "Status": (
            "Available" if total_sales is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Manually entered from Punchh Transaction Analytics."
        )
    })

    # Loyalty sales
    rows.append({
        "Section": "Sales",
        "KPI": "Loyalty Sales",
        "Value": loyalty_sales,
        "Source": "Punchh Checkin Data",
        "Status": "Available",
        "Calculation/Notes": (
            "Sum of Receipt amount, counting each distinct "
            "Transaction Number once."
        )
    })

    # Loyalty sales percentage
    loyalty_sales_rate = (
        loyalty_sales / float(total_sales) * 100
        if total_sales not in (None, 0)
        else None
    )

    rows.append({
        "Section": "Sales",
        "KPI": "% Loyalty Sales",
        "Value": loyalty_sales_rate,
        "Source": (
            "Punchh Checkin Data + "
            "Punchh Transaction Analytics"
        ),
        "Status": (
            "Available" if loyalty_sales_rate is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Loyalty Sales / Total Sales x 100."
        )
    })

    # ADTC per store
    active_stores = None
    adtc = None
    adtc_status = "Pending store information"
    adtc_notes = ""

    liability = data.get("location_liability")

    if liability is not None and "Store Number" in liability.columns:
        stores = liability.copy()

        if "Store Status" in stores.columns:
            active_status = (
                stores["Store Status"]
                .astype(str)
                .str.strip()
                .str.lower()
            )

            stores = stores[
                active_status.isin(["active", "open"])
            ]

        active_stores = stores["Store Number"].nunique()

        days_in_period = (
            pd.Timestamp(end_date) -
            pd.Timestamp(start_date)
        ).days + 1

        if (
            ASSUME_STORES_OPEN_EVERY_DAY
            and active_stores > 0
            and days_in_period > 0
        ):
            adtc = (
                loyalty_transactions /
                (active_stores * days_in_period)
            )

            adtc_status = "Estimated"
            adtc_notes = (
                f"{loyalty_transactions} loyalty transactions / "
                f"({active_stores} active stores x "
                f"{days_in_period} calendar days). "
                "Assumes every active store operated every day."
            )

    rows.append({
        "Section": "Sales",
        "KPI": "ADTC per Store",
        "Value": adtc,
        "Source": (
            "Punchh Checkin Data + "
            "Punchh Location Level Liability"
        ),
        "Status": adtc_status,
        "Calculation/Notes": adtc_notes
    })

    metrics = {
        "total_transactions": total_transactions,
        "loyalty_transactions": loyalty_transactions,
        "total_sales": total_sales,
        "loyalty_sales": loyalty_sales,
        "active_stores": active_stores
    }

    return rows, metrics
