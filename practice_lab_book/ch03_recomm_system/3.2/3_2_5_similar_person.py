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