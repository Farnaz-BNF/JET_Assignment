**Just Eat Takeaway Coding Assignment**
-
This project is a solution to the Early Careers Software Engineering coding assignment. The goal is to retrieve restaurant data from a public API using a postcode and display specific information in a simple interface.

The application fetches restaurant data, filters the relevant fields, and presents them in a clear and user-friendly format.


The script displays the following information for each restaurant:
- Name
- Cuisines
- Rating
- Address

The provided API address is [HERE](https://uk.api.just-eat.io/discovery/uk/restaurants/enriched/bypostcode/{postcode}).

**Assumptions:**
-
- The API is publicly accessible.
- The postcode provided returns valid restaurant data.
- Some restaurants may have missing fields, therefore basic handling is applied.
- Rating values are already numeric or converted where necessary.
- Only show first 10 restaurants.

**Possible Improvements:**
-
- Add error handling for API failures.
- Add sorting or filtering by rating or cuisine.
- Show all the answers and not just the first 10 restaurants.
