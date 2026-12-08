import pandas as pd


def parse_punchh_date(value):
    if pd.isna(value):
        return pd.NaT

    value = str(value).strip().replace(" IST", "")
    return pd.to_datetime(value, errors="coerce")


def parse_date_column(df, column):
    if column not in df.columns:
        return df

    df = df.copy()

    df[column] = pd.to_datetime(
        df[column].astype("string").str.replace(
            " IST", "", regex=False
        ),
        format="%B %d, %Y %I:%M %p",
        errors="coerce"
    )

    return df


def filter_by_period(df, date_column, start_date, end_date):
    if date_column not in df.columns:
        raise ValueError(
            f"Date column '{date_column}' not found."
        )

    df = df.copy()

    if not pd.api.types.is_datetime64_any_dtype(df[date_column]):
        df = parse_date_column(df, date_column)

    start = pd.Timestamp(start_date)
    end = pd.Timestamp(end_date) + pd.Timedelta(days=1)

    return df[
        (df[date_column] >= start)
        & (df[date_column] < end)
    ].copy()


def get_data_date_range(data):
    checkin = parse_date_column(
        data["checkin"], "Receipt date"
    )

    valid_dates = checkin["Receipt date"].dropna()

    if valid_dates.empty:
        raise ValueError(
            "No valid Receipt date values found in Checkin Data."
        )

    return valid_dates.min().date(), valid_dates.max().date()