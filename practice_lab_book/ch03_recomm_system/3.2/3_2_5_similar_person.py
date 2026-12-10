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