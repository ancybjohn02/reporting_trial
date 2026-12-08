
import pandas as pd

from config import (
    PRODUCT_CATEGORY_COLUMN,
    BEVERAGE_CATEGORY_VALUES,
    FOOD_CATEGORY_VALUES,
    TOP_N_PRODUCTS
)
from date_utils import filter_by_period


def get_top_products(
    receipt_items,
    start_date,
    end_date,
    category_values,
    metric_column,
    metric_label
):
    df = filter_by_period(
        receipt_items,
        "Receipt DateTime",
        start_date,
        end_date
    )

    required_columns = [
        "Menu Item ID",
        "Menu Item Name",
        PRODUCT_CATEGORY_COLUMN,
        metric_column
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Receipt Item Data missing columns: {missing}"
        )

    df = df.copy()

    df[metric_column] = pd.to_numeric(
        df[metric_column],
        errors="coerce"
    )

    df = df[
        df[PRODUCT_CATEGORY_COLUMN]
        .astype(str)
        .str.strip()
        .str.lower()
        .isin([x.lower() for x in category_values])
    ]

    df = df.dropna(
        subset=["Menu Item ID", "Menu Item Name", metric_column]
    )

    result = (
        df.groupby(
            ["Menu Item ID", "Menu Item Name"],
            as_index=False
        )[metric_column]
        .sum()
        .sort_values(metric_column, ascending=False)
        .head(TOP_N_PRODUCTS)
    )

    output = []

    for rank, (_, item) in enumerate(
        result.iterrows(),
        start=1
    ):
        output.append({
            "Rank": rank,
            "Menu Item ID": item["Menu Item ID"],
            "Menu Item Name": item["Menu Item Name"],
            metric_label: item[metric_column]
        })

    return output


def calculate_products(
    data,
    start_date,
    end_date
):
    receipt_items = data["receipt_items"]

    beverage_quantity = get_top_products(
        receipt_items,
        start_date,
        end_date,
        BEVERAGE_CATEGORY_VALUES,
        "Quantity",
        "Quantity"
    )

    beverage_sales = get_top_products(
        receipt_items,
        start_date,
        end_date,
        BEVERAGE_CATEGORY_VALUES,
        "Amount",
        "Sales"
    )

    food_quantity = get_top_products(
        receipt_items,
        start_date,
        end_date,
        FOOD_CATEGORY_VALUES,
        "Quantity",
        "Quantity"
    )

    food_sales = get_top_products(
        receipt_items,
        start_date,
        end_date,
        FOOD_CATEGORY_VALUES,
        "Amount",
        "Sales"
    )

    return {
        "Top 5 Beverages by Quantity": beverage_quantity,
        "Top 5 Beverages by Sales": beverage_sales,
        "Top 5 Food by Quantity": food_quantity,
        "Top 5 Food by Sales": food_sales
    }
