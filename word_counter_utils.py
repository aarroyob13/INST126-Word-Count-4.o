import os

def count_word_in_text(contents, word, case_choice):
    """ 
    Count how many times a word or phrase apppears in a string.
    Returns the total count.
    """

    if case_choice == "yes":
         return contents.count(word)
    else:
          return contents.lower().count(word.lower())