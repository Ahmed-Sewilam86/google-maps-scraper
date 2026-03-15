import httpx
import logging
from config import API_KEY, API_BASE_URL, SEARCH_QUERY, SEARCH_LOCATION, MAX_RESULTS


def get_place_details(place_id: str) -> dict:
    """
    Fetch detailed information for a specific place.

    Args:
        place_id (str): Google Place ID.

    Returns:
        dict: Place details data.
    """
    try:
        url = f"{API_BASE_URL}/details/json"
        params = {
            "place_id": place_id,
            "fields": "name,formatted_address,formatted_phone_number,rating,user_ratings_total,website,opening_hours,types",
            "key": API_KEY,
        }

        response = httpx.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()
        return data.get("result", {})

    except Exception as e:
        logging.error(f"Error fetching place details: {e}")
        return {}


def search_places() -> list:
    """
    Search for places using Google Maps Places API.

    Returns:
        list: List of places data.
    """
    try:
        url = f"{API_BASE_URL}/textsearch/json"
        params = {
            "query": f"{SEARCH_QUERY} in {SEARCH_LOCATION}",
            "key": API_KEY,
        }

        all_places = []
        
        while len(all_places) < MAX_RESULTS:
            response = httpx.get(url, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            results = data.get("results", [])
            all_places.extend(results)

            next_page_token = data.get("next_page_token")
            if not next_page_token or len(all_places) >= MAX_RESULTS:
                break

            params = {
                "pagetoken": next_page_token,
                "key": API_KEY,
            }

        logging.info(f"Found {len(all_places)} places.")
        return all_places[:MAX_RESULTS]

    except httpx.ConnectError:
        logging.error("No internet connection.")
        raise

    except httpx.TimeoutException:
        logging.error("API request timed out.")
        raise

    except Exception as e:
        logging.error(f"Error searching places: {e}")
        raise