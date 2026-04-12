# Just Eat Takeaway Coding Assignment

This project is a solution to the Early Careers Software Engineering coding assignment. The goal is to retrieve restaurant data from a public API using a postcode and display specific information in a simple interface.

The application fetches restaurant data, filters the relevant fields, and presents them in a clear and user-friendly format.

The script displays the following information for each restaurant:
- Name
- Cuisines
- Rating
- Address

The provided API address is [HERE](https://uk.api.just-eat.io/discovery/uk/restaurants/enriched/bypostcode/{postcode}).

## Assumptions

- The API is publicly accessible
- The postcode provided returns valid restaurant data
- Some restaurants may have missing fields, therefore basic handling is applied
- Only show the first 10 restaurants without any ranking

## Possible Improvements

- Validate user input (postcode format)
- Add error handling for API failures
- Define a restaurant class with build-in methods for data extraction and display
- Add features like sorting or filtering by rating or cuisine
- Create Dockerfile to install requiremnets and run the program across platforms

## How to Run

In a terminal, run these commands:
- Clone the repo and `cd` into the directory
- Initiate a new venv: `python3 -m venv venv`
- Install dependencies: `./venv/bin/pip install -r requirements.txt`
- Run the script: `./venv/bin/python3 JET.py {POSTCODE}`
