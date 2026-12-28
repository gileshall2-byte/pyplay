"""General utilities for accessing the ONS API.
look at API information https://developer.ons.gov.uk/tour/latest-release/
"""

import requests
import tabulate

def fetch_ons_data(endpoint: str, params: dict = None, timeout: int = 10) -> dict:
    """Fetch data from the ONS API.

    Args:
        endpoint (str): The API endpoint to access.
        params (dict, optional): Query parameters for the API request.
            limit (int, optional): Number of records to fetch. Defaults to 10.
            timeout (int, optional): Timeout for the request in seconds. Defaults to 10.
            offset (int, optional): Offset for pagination. Defaults to 0.


    Returns:
        dict: The JSON response from the API.
    """
    base_url = "https://api.beta.ons.gov.uk/v1/"
    url = f"{base_url}{endpoint}"

    response = requests.get(url, params=params, timeout=timeout)
    response.raise_for_status()  # Raise an error for bad responses

    return response.json()

if __name__ == "__main__":
    # Example usage
    data = fetch_ons_data("datasets", params={"limit": 20, "offset": 0})
    table_data = [
        {
            'id': item.get("id"),
            'title': item.get("title")
        } for item in data.get("items", [])]

    print(tabulate.tabulate(table_data, headers="keys", tablefmt="fancy_grid"))
