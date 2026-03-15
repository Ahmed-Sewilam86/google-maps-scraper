import sys
from pathlib import Path

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).resolve().parent

# Google Maps API
API_KEY = "your_api_key_here"
API_BASE_URL = "https://maps.googleapis.com/maps/api/place"

# Search settings
SEARCH_QUERY = "restaurants"
SEARCH_LOCATION = "Cairo, Egypt"
MAX_RESULTS = 20

# Output
OUTPUT_FILE = BASE_DIR / "places_report.xlsx"
LOG_FILE = BASE_DIR / "automation.log"