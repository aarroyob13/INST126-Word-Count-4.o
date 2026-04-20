# Import os so the program can work with files and directories
import os

# Import functions from the module word_counter_utils.py 
from word_counter_utils import count_word_in_text, process_directory, process_directory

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

# Store search settings together as one fixed group of values
search_settings = (found_word, case_choice)

# Make a list to store all results
results_list = []

# If the user entered a file path, search only that file
if os.path.isfile(user_path):
    try:
        with open(user_path, mode="r") as file_connection:
            contents = file_connection.read()
    except FileNotFoundError:
        print("The file could not be opened.")
        exit()

    print()
    print("The contents of that file were:")
    print(contents)
    print()

    if search_settings[1] == "yes":
        count = contents.count(search_settings[0])
    elif search_settings[1] == "no":
        count = contents.lower().count(search_settings[0].lower())
    else:
        print("Invalid choice. Defaulting to case-sensitive search.")
        count = contents.count(search_settings[0])

    message_result = (
         f"The word ({search_settings[0]}) was found " 
         f"{count} times in this file: {user_path}"
     )
 
    print(message_result)

    # Store labeled result information in a dictionary
    result_data = {
        "word": search_settings[0],
        "directory": os.path.dirname(user_path),
        "file": user_path,
        "count": count
    }

    results_list.append(result_data)

# If the user entered a directory path, search every file in that directory
elif os.path.isdir(user_path):
    directory_contents = os.listdir(user_path)

    print("The contents of that directory are:")
    print(directory_contents)
    print()

    # Build a list of only the files inside the directory
    file_list = [
        file_name for file_name in directory_contents
        if os.path.isfile(os.path.join(user_path, file_name))
    ]

    for file_name in file_list:
        full_file_path = os.path.join(user_path, file_name)

        try:
            with open(full_file_path, mode="r") as file_connection:
                contents = file_connection.read()
        except:
            print("Could not read file: " + file_name)
            continue

        if search_settings[1] == "yes":
            count = contents.count(search_settings[0])
        elif search_settings[1] == "no":
            count = contents.lower().count(search_settings[0].lower())
        else:
            count = contents.count(search_settings[0])

        message_result = (
            f"The word ({search_settings[0]}) was found "
            f"{count} times in this file: {file_name}"
        )

        print(message_result)

        result_data = {
            "word": search_settings[0],
            "directory": os.path.basename(user_path),
            "file": file_name,
            "count": count
        }

        results_list.append(result_data)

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