import os

# Function that counts words/phrase in a text
def count_word_in_text(contents: str, word: str, case_choice: str) -> int:
    """ 
    Count how many times a word or phrase apppears in a string.
    Returns the total count.
    """

    if case_choice == "yes":
         return contents.count(word)
    else:
          return contents.lower().count(word.lower())

# Test 
#print(count_word_in_text("Spam spam SPAM", "spam", "yes"))
#print(count_word_in_text("Spam spam SPAM", "spam", "no"))


# Refactored single file processing into a function 
def process_file(file_path: str, word: str, case_choice: str) -> dict:
    """
    Read one file, count the target word or phrase,
    print the results, and return a dictionary of result data.
    """

    try:
        with open(file_path, mode="r") as file_connection:
            contents = file_connection.read()
    except OSError:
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

# Test 
#print(process_file("sample.txt", "spam", "no"))

# Refactored directory processing into function

def process_directory(directory_path: str, word: str, case_choice: str) -> list:
    """
    Read every visible file in a directory,
    count the target word or phrase in each file,
    print results, and return a list of dictionaries.
    """
    results_list = []

    directory_contents = os.listdir(directory_path)

    file_list = [
        file_name for file_name in directory_contents
        if os.path.isfile(os.path.join(directory_path, file_name))
    ]
    
    for file_name in file_list:
        full_file_path = os.path.join(directory_path, file_name)

        try: 
            with open(full_file_path, mode="r") as file_connection:
                contents = file_connection.read()
        except OSError:
            print("Could not read file: " + file_name)
            continue

        count = count_word_in_text(contents, word, case_choice)

        print("The word (" + word + ") was found " + str(count) + " times in this file: " + file_name)

        result_data = {
            "word": word,
            "directory": os.path.basename(directory_path),
            "file": file_name,
            "count": count
        }

        results_list.append(result_data)

    return results_list

#Test
#print(process_directory("Word_counting_4.0/monty_python_sketches", "spam", "no"))
