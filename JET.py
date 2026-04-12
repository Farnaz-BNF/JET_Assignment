# import libraries
import json

import requests

# get input from the user
postcode = input("give a UK formatted postcode:")

# build the URL to work with
url = f"https://uk.api.just-eat.io/discovery/uk/restaurants/enriched/bypostcode/{postcode}"


def get_data(url: str):
    # make API request
    headers = {"User-Agent": "Mozilla/5.0"}
    # with headers, API thinks I'm a browser and returns json
    response = requests.get(url, headers=headers)

    # return response in a json file
    data = response.json()

    return data


def get_resturants(data: json):
    # get restaurants from the json file (data)
    restaurants = data.get(
        "restaurants", []
    )  # ta handle KeyError, returns an empty list if the key doesn't exist
    return restaurants


# print(f"found {len(restaurants)} restaurants")  # check!! (remove later)


def display_info(restaurants):
    results = []

    # loop through the first 10 restaurants
    for restaurant in restaurants[:10]:
        r = {}  # store the restaurants to add to results

        # name
        r["name"] = restaurant.get(
            "name", "N/A"
        )  # if no name, returns not available (N/A)

        # cusines
        cusines_list = restaurant.get("cusines", [])  # if no cusine, returns empty list
        r["cusines"] = ", ".join([c.get("name", "") for c in cusines_list])

        # rating
        r["rating"] = restaurant.get("rating", {}).get("starRating", "N/A")

        # address
        address_data = restaurant.get("address", {})
        r["address"] = (
            f"{address_data.get('firstLine', ''), address_data.get('city', '')}"
        )

        results.append(r)

    return results


# test the code with postcode= EC4M7RF
# remember to check the code with other postcodes


def r_print(results):
    for r in results:
        print("name:", r.get("name"))
        print("cusine:", r.get("cusines"))
        print("rating:", r.get("rating"))
        print("address:", r.get("address"))
        print("=" * 20)


def main():
    data = get_data(url)
    restaurants = get_resturants(data)
    r_info = display_info(restaurants)
    r_print(r_info)


if __name__ == "__main__":
    main()
