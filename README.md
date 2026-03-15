# Google Maps Places Scraper

A Python automation tool that searches Google Maps for businesses and places, then generates a formatted Excel report with ratings, addresses, and category breakdown.

## Features

- Search any type of business in any location
- Generate formatted Excel report with 3 sheets:
  - **Summary** — search overview and average rating
  - **Places** — detailed list sorted by rating
  - **Categories** — category breakdown

## Requirements

- Python 3.8+
- Google Maps API Key
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:
```bash
   git clone https://github.com/Ahmed-Sewilam86/google-maps-scraper.git
   cd google-maps-scraper
```

2. Create and activate virtual environment:
```bash
   python -m venv venv
   venv\Scripts\activate
```

3. Install dependencies:
```bash
   pip install -r requirements.txt
```

4. Configure settings:
```bash
   cp config.example.py config.py
```

5. Edit `config.py` and add your Google Maps API Key:
```python
   API_KEY = "your_api_key_here"
   SEARCH_QUERY = "restaurants"
   SEARCH_LOCATION = "Cairo, Egypt"
   MAX_RESULTS = 20
```

## Usage
```bash
python main.py
```

## Output

The tool generates `places_report.xlsx` with the following sheets:

| Sheet | Description |
|-------|-------------|
| Summary | Search query, location, total results, average rating |
| Places | Name, address, rating, reviews, category, status |
| Categories | Category usage breakdown |

## License

MIT License