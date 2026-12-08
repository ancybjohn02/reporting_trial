
import pandas as pd
import time
from config import DATA_DIR, FILES

def load_all_data():
    """Load all configured Punchh CSV exports."""
    data = {}

    for key, filename in FILES.items():
        file_path = DATA_DIR / filename

        print(f"Loading {filename}...")
        data[key] = load_csv(file_path)

    return data


def validate_columns(df, required_columns, file_name):
    """Check whether a dataframe contains required columns."""
    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"{file_name} is missing columns: {missing}"
        )

def load_csv(file_path):
    start = time.time()

    print(f"Loading: {file_path.name}", flush=True)

    df = pd.read_csv(
        file_path,
        dtype=str,
        low_memory=False
    )
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Remove accidental whitespace from column names
    df.columns = df.columns.astype(str).str.strip()
    print(
        f"Loaded {file_path.name}: "
        f"{len(df):,} rows in {time.time() - start:.2f} seconds",
        flush=True
    )

    return df