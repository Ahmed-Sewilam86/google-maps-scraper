import pandas as pd
import logging
from datetime import datetime
from config import SEARCH_QUERY, SEARCH_LOCATION


def process_places_data(places: list) -> dict:
    """
    Process Google Maps places data.

    Args:
        places (list): List of places from API.

    Returns:
        dict: Dictionary containing processed data.
    """
    try:
        if not places:
            raise ValueError("No places found for the given search query.")

        places_data = []
        categories = {}

        for place in places:
            # Get place types
            types = place.get("types", [])
            main_type = types[0] if types else "Unknown"
            main_type = main_type.replace("_", " ").title()

            # Count categories
            categories[main_type] = categories.get(main_type, 0) + 1

            places_data.append({
                "Name": place.get("name"),
                "Address": place.get("formatted_address"),
                "Rating": place.get("rating", "N/A"),
                "Total Reviews": place.get("user_ratings_total", 0),
                "Category": main_type,
                "Status": place.get("business_status", "N/A").replace("_", " ").title(),
            })

        # Places DataFrame
        places_df = pd.DataFrame(places_data)
        places_df = places_df.sort_values(by="Rating", ascending=False)

        # Categories breakdown
        categories_df = pd.DataFrame(
            list(categories.items()),
            columns=["Category", "Count"]
        ).sort_values(by="Count", ascending=False)

        # Summary
        summary_data = {
            "Search Query": SEARCH_QUERY,
            "Location": SEARCH_LOCATION,
            "Total Results": len(places),
            "Average Rating": round(places_df["Rating"].replace("N/A", None).dropna().astype(float).mean(), 2),
            "Report Generated": datetime.today().strftime("%Y-%m-%d"),
        }
        summary_df = pd.DataFrame([summary_data])

        logging.info("Places data processed successfully.")

        return {
            "summary": summary_df,
            "places": places_df,
            "categories": categories_df,
        }

    except Exception as e:
        logging.error(f"Error processing places data: {e}")
        raise