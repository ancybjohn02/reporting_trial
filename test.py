
import pandas as pd
from config import DATA_DIR, FILES

path = DATA_DIR / FILES["receipt_items"]

df = pd.read_csv(
    path,
    usecols=[
        "Menu Item ID",
        "Menu Item Name",
        "Menu Item Family",
        "Menu Item Group"
    ],
    dtype=str,
    low_memory=False
)

summary = (
    df.groupby(
        ["Menu Item Family", "Menu Item Group"],
        dropna=False
    )
    .agg(
        Row_Count=("Menu Item ID", "size"),
        Unique_Items=("Menu Item ID", "nunique"),
        Sample_Items=(
            "Menu Item Name",
            lambda x: " | ".join(
                x.dropna().drop_duplicates().head(12)
            )
        )
    )
    .reset_index()
)

print(summary.to_string(index=False))
