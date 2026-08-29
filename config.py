"""
Configuration settings for Government Schemes Portal
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

# -----------------------------
# Application
# -----------------------------
APP_NAME = os.getenv(
    "APP_NAME",
    "Government Schemes & Scholarships Portal"
)

APP_VERSION = "1.0.0"
DEBUG = os.getenv("DEBUG", "False").lower() == "true"

# -----------------------------
# Project Directories
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"

SCHEMES_DB_FILE = DATA_DIR / "schemes_db.json"
CATEGORIES_FILE = DATA_DIR / "categories.json"

# -----------------------------
# Groq Configuration
# -----------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)

# -----------------------------
# Streamlit
# -----------------------------
STREAMLIT_PORT = int(
    os.getenv("STREAMLIT_SERVER_PORT", 8501)
)

STREAMLIT_HEADLESS = (
    os.getenv("STREAMLIT_SERVER_HEADLESS", "true")
    .lower() == "true"
)

# -----------------------------
# UI Theme
# -----------------------------
PRIMARY_COLOR = "#2563EB"
SECONDARY_COLOR = "#F8FAFC"
SUCCESS_COLOR = "#10B981"
WARNING_COLOR = "#F59E0B"
ERROR_COLOR = "#EF4444"

# -----------------------------
# Pagination
# -----------------------------
ITEMS_PER_PAGE = 10
MAX_SEARCH_RESULTS = 50

# -----------------------------
# Supported JSON Fields
# -----------------------------
SCHEME_FIELDS = [
    "id",
    "scheme_name",
    "category",
    "department",
    "government",
    "state",
    "benefit",
    "eligibility",
    "target_group",
    "application_mode",
    "official_source",
]

# -----------------------------
# Categories
# -----------------------------
DEFAULT_CATEGORIES = [
            "All",
            "Agriculture",
            "Education",
            "Medical",
            "Startup/MSME/Business",
            "Employment, Skill & Youth Development",
            "Women & Child Welfare",
            "Housing & Rural/Urban Development",
            "Transport",
            "Fisheries & Animal Husbandry",
            "Handloom & Artisan Welfare",
            "Energy & Environment",
            "Disability Welfare",
            "Sports, Arts & Culture",
            "Caste & Community Welfare",
            "Ex-Servicemen & Defence Welfare",
]

# -----------------------------
# Validation
# -----------------------------
def validate_config():
    errors = []

    if not GROQ_API_KEY:
        errors.append("GROQ_API_KEY is missing (.env file)")

    if not DATA_DIR.exists():
        errors.append(f"Missing data folder: {DATA_DIR}")

    if not SCHEMES_DB_FILE.exists():
        errors.append(f"Missing schemes database: {SCHEMES_DB_FILE}")

    return errors


def get_config(key, default=None):
    return globals().get(key, default)


if __name__ == "__main__":

    print("=" * 50)
    print(APP_NAME)
    print("=" * 50)

    print("Version :", APP_VERSION)
    print("Debug   :", DEBUG)
    print("Database:", SCHEMES_DB_FILE)

    errors = validate_config()

    if errors:
        print("\nConfiguration Errors:")
        for error in errors:
            print(" -", error)
    else:
        print("\nConfiguration Loaded Successfully.")