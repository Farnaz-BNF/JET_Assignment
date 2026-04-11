# import libraries
import requests
import json

# get input from the user
postcode = input("give a UK formatted postcode:")

# build the URL to work with
URL = f'https://uk.api.just-eat.io/discovery/uk/restaurants/enriched/bypostcode/{postcode}'

# make API request
headers = {
    "User-Agent": "Mozilla/5.0"
}
# with headers, API thinks I'm a browser and returns json
response = requests.get(URL, headers=headers)

# return response in a json file
data = response.json()

# get restaurants from the json file (data)
restaurants = data.get("restaurants", []) # ta handle KeyError, returns an empty list if the key doesn't exist

# loop through the first 10 restaurants


# test the code with postcode= EC4M7RF
# remember to check the code with other postcodes!
for restaurant in restaurants[:10]:
    print(restaurant)
