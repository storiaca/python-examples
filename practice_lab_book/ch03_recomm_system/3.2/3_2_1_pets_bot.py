# Favourite Pets Bot
# Author: Aleksandar Ristic
# Date: 02/12/2026
# Find o/t whether the survey−takers like cats
# or dogs more

from pathlib import Path

# Look for the CSV in the same folder as this script
file = open(Path(__file__).parent / "favourites-survey.csv")

# Get the header information
header = file.readline()
print(header)

# Initialize tallies
cat_tally = 0
dog_tally = 0

for line in file:
  
  # Split the data into a list
  datalist = line.strip().split(",")

  # Access the element of the list
  # corresponding to pet
  pet = datalist[3]

  if "Cat" in pet:
    cat_tally += 1
  elif "Dog" in pet:
    dog_tally += 1

# Prints out tallies for cat and dog
print("Cat people:", cat_tally)
print("Dog people:", dog_tally)