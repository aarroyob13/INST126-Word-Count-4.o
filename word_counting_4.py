# Import os so the program can work with files and directories
import os

#Import sys so the program can also take input from command-line arguments
import sys

# Import functions from the module word_counter_utils.py 
from word_counter_utils import process_file, process_directory

# Show the user the current working directory
current_dir = os.getcwd()
print("Current working directory:")
print(current_dir)
print()

# Show the user the contents of the current working directory
current_contents = os.listdir(current_dir)
print("Contents of this directory:")
print(current_contents)
print()

# Allow user to run program with command-line arguments.
# Example:
# pyhton word_counting_4.py monty_python_sketches spam no
# sys.argv[0] = script name

if len(sys.argv) == 4:
    user_path = sys.argv[1] # Path
    found_word = sys.argv[2] # word or phrase
    case_choice = sys.argv[3].lower() # case choice

    print("Using command-line arguments:")
    print("Path:", user_path)
    print("Word or phrase:", found_word)
    print("Case-sensitive choice:", case_choice)
    print()

# The following validate path, word or phrase, and case choice even when using command-line arguments
    if not os.path.exists(user_path):
        raise ValueError("The path provided in the command-line arguments does not exist.")

    if found_word.count(" ") > 1:
        raise ValueError("Please enter only a single word or a two-word phrase.")

    if case_choice != "yes" and case_choice != "no":
        raise ValueError("Case choice must be yes or no.")

else:
# Orginal input section still works if no command-line arguments are used 

# Ask the user for a file path or directory path
    user_path = input("Enter the name or full path of a text file or directory to analyze: ")

# Keep asking until the user enters a valid file or directory
    while not os.path.exists(user_path):
        print("That path was not valid.")
        user_path = input ("Please enter the name or full path of an existing file or directory: ")

# Ask the user for the word or phrase to count
    found_word = input("Enter a single word or a two-word phrase that you want to count: ")

# Stop the program if the user enters more than two words
    if found_word.count(" ") > 1:
        raise ValueError("Please enter only a single word or a two-word phrase.")

# Ask the user whether the count should be case-sensitive
    case_choice = input("Should the search be case-sensitive? Enter yes or no: ").lower()

# keep asking until the user enters yes or no
    while case_choice != "yes" and case_choice != "no":
     print("Invalid choice.")
     case_choice = input("Please enter yes or no: ").lower()

# Store search setting together in a tuple
search_settings = (found_word, case_choice)

# Make a list to store all results
results_list = []

# If the user entered a file, process just that file
if os.path.isfile(user_path):
    result = process_file(user_path, search_settings[0], search_settings[1])

# Avoid appending None if the file could not be processed 
    if result is not None:
        results_list.append(result)

# If the user entered a directory, process every file in that directory
elif os.path.isdir(user_path):
    results_list = process_directory(user_path, search_settings[0], search_settings[1])

# Write a readable text results file
with open("wordcount_results.txt", mode="w") as results_file:
    for result in results_list:
        results_message = (
            f"The word ({result['word']}) was found "
            f"{result['count']} times in this file: {result['file']}"
        )
        results_file.write(results_message + "\n")

# Write a CSV results file
with open("wordcount_results.csv", mode="w") as csv_file:
    for result in results_list:
        csv_line = (
            f"{result['word']},"
            f"{result['directory']},"
            f"{result['file']},"
            f"{result['count']}"
        )
        csv_file.write(csv_line + "\n")