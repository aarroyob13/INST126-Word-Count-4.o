import os

# Function that counts words/phrase in a text
def count_word_in_text(contents, word, case_choice):
    """ 
    Count how many times a word or phrase apppears in a string.
    Returns the total count.
    """

    if case_choice == "yes":
         return contents.count(word)
    else:
          return contents.lower().count(word.lower())


# Refactored single file processing into a function 
def process_file(file_path, word, case_choice):
    """
    Read one file, count the target word or phrase,
    print the results, and return a dictionary of result data.
    """

    try:
        with open(file_path, "r") as file_connection:
            contents = file_connection.read()
    except:
        print("Could not read file.")
        return None

    count = count_word_in_text(contents, word, case_choice)

    print("The word (" + word + ") was found " + str(count) + " times in this file: " + file_path)

    result_data = {
        "word": word,
        "directory": os.path.dirname(file_path),
        "file": file_path,
        "count": count
    }

    return result_data