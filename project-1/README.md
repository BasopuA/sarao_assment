# TopNFrequentWords (Python)
## Description

This project provides a TopNFrequentWords class that finds and displays the top N most frequent words in a given text. It processes the text by counting word occurrences, sorting them by frequency, and then displaying the most frequent words.

## How It Works
The TopNFrequentWords class:
Stores and counts words: The class tracks word frequencies using a dictionary.
Processes words: It cleans and processes words by converting them to lowercase and removing simple punctuation (periods and commas).
Returns the top N words: The class sorts words by their frequency and retrieves the top N frequent words.
## Methods:
__init__(self, n=10): Initializes the class with a specified number of top frequent words (default is 10).
process_word(self, word: str): Processes a word, cleaning it and updating its frequency in the word count dictionary.
get_top_n(self) -> List[Tuple[str, int]]: Returns the top N words along with their frequencies, sorted by frequency.
display(self, text: str) -> None: Processes the provided text and prints the top N words and their frequencies.
Example Usage
from display_words import DisplayTopWordsCount

text = "Hello world Hello Python Python is great"
num_words = 2

DisplayTopWordsCount(num_words, text)
Example Output:
Top words:
python : 2
hello : 2

## How to Run It

Open your terminal and navigate to the project folder:

git clone : https://github.com/abasopu/Anele.git
cd project-1
python3 app.py