
from datetime import datetime

from data_loader import load_all_data
from date_utils import get_data_date_range

from membership import calculate_membership
from sales import calculate_sales
from behavior import calculate_behavior
from offers import calculate_offers
from comms import calculate_comms
from products import calculate_products

from kpi_output import (
    save_kpi_output,
    save_product_output
)


def get_reporting_period(data):
    # Automatically detect date range from Checkin Data
    default_start, default_end = get_data_date_range(data)

    print("\nEnter the reporting period.")
    print(
        f"Available data range: {default_start} to {default_end}"
    )

    start_input = input(
        f"Start date (YYYY-MM-DD) [{default_start}]: "
    ).strip()

    end_input = input(
        f"End date (YYYY-MM-DD) [{default_end}]: "
    ).strip()

    start_date = (
        datetime.strptime(start_input, "%Y-%m-%d").date()
        if start_input
        else default_start
    )

    end_date = (
        datetime.strptime(end_input, "%Y-%m-%d").date()
        if end_input
        else default_end
    )

    if start_date > end_date:
        raise ValueError(
            "Start date cannot be after end date."
        )

    return start_date, end_date


def run():
    print("\nLoading Punchh CSV exports...")
    data = load_all_data()

    start_date, end_date = get_reporting_period(data)

    all_rows = []
    print("\nLoaded Reward Data columns:")
    print([repr(col) for col in data["rewards"].columns])

    print("\nCalculating membership KPIs...")
    membership_rows, membership_metrics = calculate_membership(
        data, start_date, end_date
    )
    all_rows.extend(membership_rows)

    print("\nCalculating sales KPIs...")
    sales_rows, sales_metrics = calculate_sales(
        data, start_date, end_date
    )
    all_rows.extend(sales_rows)

    print("\nCalculating customer behaviour KPIs...")
    behavior_rows = calculate_behavior(
        membership_metrics, sales_metrics
    )
    all_rows.extend(behavior_rows)

    print("\nCalculating offer KPIs...")
    offer_rows = calculate_offers(
        data, start_date, end_date
    )
    all_rows.extend(offer_rows)

    print("\nReading communications dashboard inputs...")
    comms_rows = calculate_comms()
    all_rows.extend(comms_rows)

    print("\nCalculating product KPIs...")
    product_results = calculate_products(
        data, start_date, end_date
    )

    save_kpi_output(all_rows, start_date, end_date)

    save_product_output(
        product_results, start_date, end_date
    )

    print("\nKPI calculation completed.")


if __name__ == "__main__":
    run()
