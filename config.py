
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# CSV exports available for loading
FILES = {
    "guest": "guest.csv",
    "checkin": "checkin.csv",
    "locations": "locations.csv",
    "location_liability": "location_level_liability.csv",
    "receipt_items": "receipt_item.csv",
    "redemptions": "redemption.csv",
    "rewards": "reward.csv"
}

# Values manually obtained from Punchh dashboards
DASHBOARD_INPUTS = {
    "Total Members": {
        "value": 2_465_925,
        "source": "Punchh Guest Tab"
    },

    "Total Transactions": {
        "value": None,
        "source": "Punchh Transaction Analytics report"
    },

    "Total Sales": {
        "value": None,
        "source": "Punchh Transaction Analytics report"
    },

    "Emails Sent": {
        "value": None,
        "source": "Punchh Individual Campaign Analytics"
    },

    "Emails Delivered": {
        "value": None,
        "source": "Punchh Individual Campaign Analytics"
    },

    "Unique Email Opens": {
        "value": None,
        "source": "Punchh Individual Campaign Analytics"
    },

    "Unique Email Clicks": {
        "value": None,
        "source": "Punchh Individual Campaign Analytics"
    },

    "Push Sent": {
        "value": None,
        "source": "Punchh Individual Campaign Analytics"
    },

    "Push Delivered": {
        "value": None,
        "source": "Punchh Individual Campaign Analytics"
    },

    "Unique Push Opens": {
        "value": None,
        "source": "Punchh Individual Campaign Analytics"
    }
}

TOTAL_MEMBERS = DASHBOARD_INPUTS["Total Members"]["value"]

# Checkin qualification assumptions
QUALIFYING_CHECKIN_STATUS = ["loyalty"]
REQUIRE_APPROVED_CHECKIN = True
REQUIRE_COUNT_AS_VISIT = False
QUALIFYING_CHECKIN_TYPES = None

# Redemption success configuration
# Confirm which field contains the successful status in your export.
REDEMPTION_SUCCESS_COLUMN = "Redemption Code Status"
SUCCESSFUL_REDEMPTION_STATUSES = ["processed"]

# Product category mapping
PRODUCT_CATEGORY_COLUMN = "Menu Item Family"

BEVERAGE_CATEGORY_VALUES = [
    "Beverages",
    "Beverage"
]

FOOD_CATEGORY_VALUES = [
    "Food",
    "Foods"
]

TOP_N_PRODUCTS = 5

# ADTC assumption:
# True = estimate using active stores x calendar days.
ASSUME_STORES_OPEN_EVERY_DAY = True
