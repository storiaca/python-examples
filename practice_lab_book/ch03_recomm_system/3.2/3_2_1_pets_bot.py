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

# Get the firts line of data
data = file.readline()
print(data)

# Split the data into a list
datalist = data.strip().split(",")
print(datalist)
