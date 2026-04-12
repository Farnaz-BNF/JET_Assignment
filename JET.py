import requests
import sys
from tabulate import tabulate


def get_url(postcode):
    if len (sys.argv) > 1:
        postcode = sys.argv[1]
    else:
        # get input from the user
        postcode = input("give a UK formatted postcode:")

    url = f"https://uk.api.just-eat.io/discovery/uk/restaurants/enriched/bypostcode/{postcode}"

    return url


def get_data(url):
    # with user-agent header API thinks I'm a browser
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    data = response.json()

    return data


def get_resturants(data):
    restaurants = data.get(
        "restaurants", []
    )  # ta handle KeyError, returns an empty list if the key doesn't exist
    return restaurants


def process_restaurants(restaurants):
    results = []

    for restaurant in restaurants[:10]:
        r = {}

        r["name"] = restaurant.get(
            "name", "N/A"
        )  # if no name, returns not available (N/A)

        cusines_list = restaurant.get("cuisines", [])
        r["cuisines"] = ", ".join([c.get("name", "") for c in cusines_list])

        r["rating"] = restaurant.get("rating", {}).get("starRating", "N/A")

        address_data = restaurant.get("address", {})
        r["address"] = (
            f"{address_data.get('firstLine', '')}, {address_data.get('city', '')}"
        )

        results.append(r)

    return results


def display_results(results):
    for r in results:
        print("name:", r.get("name"))
        print("cuisine:", r.get("cuisines"))
        print("rating:", r.get("rating"))
        print("address:", r.get("address"))
        print("~" * 50)


def display_results_table(results):
    headers = results[0].keys()
    rows = [x.values() for x in results]
    print(tabulate(rows, headers, tablefmt="grid"))


def main():
    url = get_url(postcode="")
    data = get_data(url)
    restaurants = get_resturants(data)
    r_info = process_restaurants(restaurants)
    display_results_table(r_info)


if __name__ == "__main__":
    main()
