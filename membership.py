
import pandas as pd

from config import (
    TOTAL_MEMBERS,
    QUALIFYING_CHECKIN_STATUS,
    REQUIRE_APPROVED_CHECKIN,
    REQUIRE_COUNT_AS_VISIT,
    QUALIFYING_CHECKIN_TYPES
)
from date_utils import filter_by_period


def get_qualifying_checkins(
    checkin,
    start_date,
    end_date
):
    """Return qualifying loyalty checkins for the reporting period."""
    df = filter_by_period(
        checkin,
        "Receipt date",
        start_date,
        end_date
    )

    required = [
        "User ID",
        "Transaction Number",
        "Status",
        "Approved",
        "Receipt date"
    ]

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Checkin Data missing columns: {missing}"
        )

    df = df.copy()

    df["Status"] = (
        df["Status"].astype(str).str.strip().str.lower()
    )

    allowed_statuses = [
        x.lower()
        for x in QUALIFYING_CHECKIN_STATUS
    ]

    df = df[df["Status"].isin(allowed_statuses)]

    if REQUIRE_APPROVED_CHECKIN:
        approved = (
            df["Approved"].astype(str).str.strip().str.lower()
        )
        df = df[approved.isin(["true", "1", "yes"])]

    if REQUIRE_COUNT_AS_VISIT:
        count_visit = (
            df["Count as visit"]
            .astype(str)
            .str.strip()
            .str.lower()
        )
        df = df[count_visit.isin(["true", "1", "yes"])]

    if QUALIFYING_CHECKIN_TYPES is not None:
        df = df[
            df["Checkin type"].isin(
                QUALIFYING_CHECKIN_TYPES
            )
        ]

    df = df[
        df["User ID"].notna()
        & df["User ID"].astype(str).str.strip().ne("")
        & df["Transaction Number"].notna()
        & df["Transaction Number"].astype(str).str.strip().ne("")
    ]

    return df


def calculate_membership(
    data,
    start_date,
    end_date
):
    guest = data["guest"]
    checkin = data["checkin"]

    rows = []

    # Total members: manually supplied from Punchh Guest Tab
    total_members = TOTAL_MEMBERS

    rows.append({
        "Section": "Membership",
        "KPI": "Total Members",
        "Value": total_members,
        "Source": "Punchh Guest Tab",
        "Status": "Available",
        "Calculation/Notes": "Manually supplied lifetime member count."
    })

    # New member signups
    new_signups = filter_by_period(
        guest,
        "Loyalty Guest Signup Date",
        start_date,
        end_date
    )

    new_signups_count = (
        new_signups["User ID"].nunique()
        if "User ID" in new_signups.columns
        else None
    )

    rows.append({
        "Section": "Membership",
        "KPI": "New Member Signups",
        "Value": new_signups_count,
        "Source": "Punchh Guest Data",
        "Status": "Available",
        "Calculation/Notes": (
            "Distinct User ID where Loyalty Guest Signup Date "
            "falls within the reporting period."
        )
    })

    # Monthly active members
    qualifying = get_qualifying_checkins(
        checkin,
        start_date,
        end_date
    )

    active_members = qualifying["User ID"].nunique()

    rows.append({
        "Section": "Membership",
        "KPI": "Monthly Active Members",
        "Value": active_members,
        "Source": "Punchh Checkin Data",
        "Status": "Available",
        "Calculation/Notes": (
            "Distinct User ID with at least one qualifying "
            "loyalty transaction in the period."
        )
    })

    # Active member rate
    active_rate = (
        active_members / total_members * 100
        if total_members not in (None, 0)
        else None
    )

    rows.append({
        "Section": "Membership",
        "KPI": "Active Member Rate",
        "Value": active_rate,
        "Source": "Punchh Checkin Data + Punchh Guest Tab",
        "Status": (
            "Available" if active_rate is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Monthly Active Members / Total Members x 100."
        )
    })

    # Repeat members: current requested definition is 1+ transactions
    transaction_counts = (
        qualifying.groupby("User ID")["Transaction Number"]
        .nunique()
    )

    repeat_members = int(
        (transaction_counts >= 1).sum()
    )

    rows.append({
        "Section": "Membership",
        "KPI": "Repeat Members",
        "Value": repeat_members,
        "Source": "Punchh Checkin Data",
        "Status": "Available",
        "Calculation/Notes": (
            "Distinct members with at least one qualifying "
            "loyalty transaction, following the current definition. "
            "This is identical to Monthly Active Members."
        )
    })

    metrics = {
        "total_members": total_members,
        "new_signups": new_signups_count,
        "active_members": active_members,
        "repeat_members": repeat_members,
        "qualifying_checkins": qualifying
    }

    return rows, metrics
