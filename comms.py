
from config import DASHBOARD_INPUTS


def get_value(name):
    return DASHBOARD_INPUTS.get(name, {}).get("value")


def get_source(name):
    return DASHBOARD_INPUTS.get(
        name, {}
    ).get("source", "Punchh Individual Campaign Analytics")


def calculate_rate(numerator, denominator):
    if numerator is None or denominator in (None, 0):
        return None

    return float(numerator) / float(denominator) * 100


def calculate_comms():
    rows = []

    # Read dashboard inputs
    emails_sent = get_value("Emails Sent")
    emails_delivered = get_value("Emails Delivered")
    email_opens = get_value("Unique Email Opens")
    email_clicks = get_value("Unique Email Clicks")

    push_sent = get_value("Push Sent")
    push_delivered = get_value("Push Delivered")
    push_opens = get_value("Unique Push Opens")

    # Email metrics
    email_metrics = [
        ("Emails Sent", emails_sent),
        ("Emails Delivered", emails_delivered),
        ("Unique Email Opens", email_opens),
        ("Unique Email Clicks", email_clicks)
    ]

    for name, value in email_metrics:
        rows.append({
            "Section": "Communications",
            "KPI": name,
            "Value": value,
            "Source": get_source(name),
            "Status": (
                "Available" if value is not None
                else "Pending dashboard input"
            ),
            "Calculation/Notes": (
                "Manually entered from Punchh Individual Campaign Analytics."
            )
        })

    email_open_rate = calculate_rate(
        email_opens,
        emails_delivered
    )

    email_click_rate = calculate_rate(
        email_clicks,
        emails_delivered
    )

    rows.append({
        "Section": "Communications",
        "KPI": "Email Open Rate",
        "Value": email_open_rate,
        "Source": "Punchh Individual Campaign Analytics",
        "Status": (
            "Available" if email_open_rate is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Unique Email Opens / Emails Delivered x 100."
        )
    })

    rows.append({
        "Section": "Communications",
        "KPI": "Email Click Rate",
        "Value": email_click_rate,
        "Source": "Punchh Individual Campaign Analytics",
        "Status": (
            "Available" if email_click_rate is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Unique Email Clicks / Emails Delivered x 100."
        )
    })

    # Push metrics
    push_metrics = [
        ("Push Sent", push_sent),
        ("Push Delivered", push_delivered),
        ("Unique Push Opens", push_opens)
    ]

    for name, value in push_metrics:
        rows.append({
            "Section": "Communications",
            "KPI": name,
            "Value": value,
            "Source": get_source(name),
            "Status": (
                "Available" if value is not None
                else "Pending dashboard input"
            ),
            "Calculation/Notes": (
                "Manually entered from Punchh Individual Campaign Analytics."
            )
        })

    push_open_rate = calculate_rate(
        push_opens,
        push_delivered
    )

    rows.append({
        "Section": "Communications",
        "KPI": "Push Open Rate",
        "Value": push_open_rate,
        "Source": "Punchh Individual Campaign Analytics",
        "Status": (
            "Available" if push_open_rate is not None
            else "Pending dashboard input"
        ),
        "Calculation/Notes": (
            "Unique Push Opens / Push Delivered x 100."
        )
    })

    return rows
