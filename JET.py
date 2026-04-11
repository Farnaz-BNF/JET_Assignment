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

# test the code
print("Number of restaurants:", len(data["restaurants"]))
