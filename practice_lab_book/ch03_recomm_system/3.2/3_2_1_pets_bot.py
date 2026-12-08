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

# Using comparasion operators, make a
# statement about the cat vs. dog result
if cat_tally < dog_tally:
  print("Dog lovers win!")
elif cat_tally> dog_tally:
  print("There are more cat people in the class!")
elif cat_tally == dog_tally:
  print("It's a tie")

# A few other things you culd say
if cat_tally < 1:
  print("No one is a cat person!")
elif 50 < cat_tally and cat_tally < dog_tally:
  print("Lots of cat people, but not as manu as dogs!")

# Save results in file
outfile = open(Path(__file__).parent / "favourites-results.tsv", "w")
outfile.write("Pet\tTally\n")
outfile.write("Cats"+"\t"+str(cat_tally)+"\n")
outfile.write("Dogs"+"\t"+str(dog_tally)+"\n")
file.close()
outfile.close()
