# Word Counting 4.0

## What This Program Does

This program counts how many times a word or two-word phrase appears in a text file or in every visible file inside a directory.

## How To Run It

Open the terminal in the folder that contains `word_counting_4.py` and type:

python word_counting_4.py

The program will ask for a file or directory path, the word or phrase to count, and whether the search should be case-sensitive.

## Command-Line Option

You can also run it with command-line arguments:

python word_counting_4.py monty_python_sketches spam no

The first argument is the file or directory path. The second argument is the word or phrase. The third argument is the case-sensitive choice, which should be `yes` or `no`.

## Features Included

- Counts a word or two-word phrase in one file.
- Counts a word or two-word phrase in every visible file in a directory.
- Allows case-sensitive or case-insensitive searching.
- Keeps asking for a valid path if the user enters one that does not exist.
- Stops with an error message if the user enters more than two words.
- Prints results in the terminal.
- Writes readable results to `wordcount_results.txt`.
- Writes CSV-style results to `wordcount_results.csv`.
- Uses helper functions from `word_counter_utils.py`.

## Notes

The directory option only checks files directly inside that folder. It does not search inside folders inside that folder.