
import pandas as pd

from config import OUTPUT_DIR


def save_kpi_output(rows, start_date, end_date):
    df = pd.DataFrame(rows)

    output_file = (
        OUTPUT_DIR /
        f"punchh_kpis_{start_date}_{end_date}.csv"
    )

    df.to_csv(
        output_file,
        index=False
    )

    print(f"\nKPI output saved to: {output_file}")

    return output_file


def save_product_output(products, start_date, end_date):
    saved_files = []

    for kpi_name, product_rows in products.items():
        df = pd.DataFrame(product_rows)

        safe_name = (
            kpi_name.lower()
            .replace(" ", "_")
        )

        output_file = (
            OUTPUT_DIR /
            f"{safe_name}_{start_date}_{end_date}.csv"
        )

        df.to_csv(
            output_file,
            index=False
        )

        saved_files.append(output_file)

    print("\nProduct ranking files saved.")

    return saved_files
