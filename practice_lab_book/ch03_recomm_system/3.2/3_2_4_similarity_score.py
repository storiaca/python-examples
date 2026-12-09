# Comparing two person’s favourite movies
# Author/ Aleksandar Ristic
# Date: 09/12/20026
# Description: Finds out how similar two persons
# are by comparing their favourite movies lists

# Get the favourite movies for each person
angelica_favourite_movies = ["Big Hero 6","Inside Out","Wall−E"]
victor_favourite_movies = ["Big Hero 6","Star Wars","Wall−E"]

# Initialize a common interests counter
common_interests_counter = 0

# Go through all the favourite movies
# of the first person
for movie in angelica_favourite_movies:
  # Is that movie also in the 2nd person’s list?
  if movie in victor_favourite_movies:

    # Add to the common interest counter
    common_interests_counter += 1

# Print the result
print(common_interests_counter)