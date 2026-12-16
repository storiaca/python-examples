# Most Similar Person Finder
# Author: Aleksandar Ristic
# Date:10/12/2026
# Description: Find the person with the largest
# similarity score

from pathlib import Path

# Open the file
# Remove/process header
file = open(Path(__file__).parent / "favourites-survey.csv")
header = file.readline()

# Read the first line of data
# representing my preferences
my_favourites = file.readline().strip().split(",")[2:]
print(my_favourites)

# Initialize variables for top friend (no one)
# and top score (0)
top_friend = ""
top_score = 0
top_friends = []

# Go throuhg each line of the file
for person in file:
   # Get their favourites
   person_data = person.strip().split(",")
   # All the elements after the person's name
   person_favourites = person_data[2:]
   person_name = person_data[1]

   # Get similarity score
   common_interest_tally = 0
   # For each of my favourites things
   # check if it's also in theirs
   for favourite in my_favourites:
      if favourite in person_favourites:
         common_interest_tally += 1

   # Check if their score is higher than
   # the current top score
   if common_interest_tally > top_score:
     # If so, set the top friend name to them
     top_friend = person_name
     # and update the top score
     top_score = common_interest_tally

   # If their score is above 2, add them
   # to the list of top friends
   if common_interest_tally > 2:
     top_friends += [person_name]

# Print the top friend
print(top_friend, top_score)    
print(top_friends)