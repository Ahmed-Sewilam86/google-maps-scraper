import logging
from config import OUTPUT_FILE, LOG_FILE, SEARCH_QUERY, SEARCH_LOCATION
from api_client import search_places
from data_processor import process_places_data
from report_generator import generate_excel_report


def setup_logging():
    """
    Configure logging settings.
    """
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def main():
    """
    Main execution pipeline for Google Maps scraper.
    """
    try:
        logging.info("Google Maps scraper process started.")

        print(f"Searching for: {SEARCH_QUERY} in {SEARCH_LOCATION}")

        # Step 1: Search places
        places = search_places()

        # Step 2: Process data
        processed_data = process_places_data(places)

        # Step 3: Generate report
        generate_excel_report(str(OUTPUT_FILE), processed_data)

        logging.info("Google Maps scraper process completed successfully.")
        print("Places report generated successfully.")
        print(f"Report saved to: {OUTPUT_FILE}")

    except Exception as e:
        logging.error(f"Google Maps scraper process failed: {e}")
        print("An error occurred. Check the log file for details.")


if __name__ == "__main__":
    setup_logging()
    main()