
from config import (
    REDEMPTION_SUCCESS_COLUMN,
    SUCCESSFUL_REDEMPTION_STATUSES
)
from date_utils import filter_by_period


def calculate_offers(data, start_date, end_date):

    rewards = data["rewards"].copy()
    redemptions = data["redemptions"].copy()

    rows = []

    # --------------------------------------------------
    # 1. OFFERS ISSUED
    # --------------------------------------------------

    issued = filter_by_period(
        rewards,
        "Date",
        start_date,
        end_date
    )

    issued = issued[
        issued["Reward ID"].notna()
        & issued["Reward ID"].astype(str).str.strip().ne("")
    ].copy()

    offers_issued = issued["Reward ID"].nunique()

    rows.append({
        "Section": "Offers",
        "KPI": "Offers Issued",
        "Value": offers_issued,
        "Source": "Punchh Reward Data",
        "Status": "Available",
        "Calculation/Notes": (
            "Distinct Reward ID records issued during the reporting period."
        )
    })

    # --------------------------------------------------
    # 2. OFFERS REDEEMED
    # --------------------------------------------------

    redeemed_period = filter_by_period(
        redemptions,
        "Date",
        start_date,
        end_date
    )

    if REDEMPTION_SUCCESS_COLUMN not in redeemed_period.columns:
        raise ValueError(
            f"Redemption Data does not contain "
            f"'{REDEMPTION_SUCCESS_COLUMN}'."
        )

    success_values = (
        redeemed_period[REDEMPTION_SUCCESS_COLUMN]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    successful = redeemed_period[
        success_values.isin(
            [x.lower() for x in SUCCESSFUL_REDEMPTION_STATUSES]
        )
    ].copy()

    successful = successful[
        successful["Redemption ID"].notna()
        & successful["Redemption ID"].astype(str).str.strip().ne("")
    ]

    offers_redeemed = successful["Redemption ID"].nunique()

    rows.append({
        "Section": "Offers",
        "KPI": "Offers Redeemed",
        "Value": offers_redeemed,
        "Source": "Punchh Redemption Data",
        "Status": "Available - validate success status",
        "Calculation/Notes": (
            "Distinct successful Redemption ID in the reporting period. "
            "Success is determined using the configured status field."
        )
    })

    # --------------------------------------------------
    # 3. REDEMPTION RATE
    # --------------------------------------------------

    # Keep only Redemption ID from successful redemptions.
    # This prevents duplicate Reward ID columns during the join.

    successful_redemptions = successful[
        ["Redemption ID"]
    ].drop_duplicates()

    issued_with_redemption = issued[
        issued["Redemption ID"].notna()
        & issued["Redemption ID"].astype(str).str.strip().ne("")
    ].merge(
        successful_redemptions,
        on="Redemption ID",
        how="inner"
    )

    redeemed_issued_rewards = (
        issued_with_redemption["Reward ID"].nunique()
    )

    redemption_rate = (
        redeemed_issued_rewards / offers_issued * 100
        if offers_issued > 0
        else None
    )

    rows.append({
        "Section": "Offers",
        "KPI": "Redemption Rate",
        "Value": redemption_rate,
        "Source": "Punchh Reward Data + Redemption Data",
        "Status": (
            "Available - validate success status"
            if redemption_rate is not None
            else "Not calculable"
        ),
        "Calculation/Notes": (
            "Distinct issued Reward IDs linked to successful redemptions "
            "/ distinct Reward IDs issued in the reporting period x 100. "
            "This is an issued-reward cohort calculation."
        )
    })

    return rows
