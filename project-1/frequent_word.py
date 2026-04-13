from typing import List, Tuple


class TopNFrequentWords:
    """
        A class to find and display the top N most frequent words.

        Attributes:
            n (int): The number of top words to retrieve.
            word_counts (dict): A dictionary to store word counts.

        Methods:
            process_word(word: str): Cleans and counts occurrences of a word.
            get_top_n() -> List[Tuple[str, int]]: Returns the top N words with their counts.
            display(text: str) -> None: Displays the top N words from the given text.
    """
    def __init__(self, n=10):
        """
        Initializes the TopNFrequentWords object with a specified number of top words to track.

        :param n: The number of top frequent words to retrieve (default is 10).
        """
        self.n = n
        self.word_counts = {}

    def process_word(self, word: str):
        """
        Processes a word by cleaning it (converting to lowercase and removing punctuation)
        and updating its count in the `word_counts` dictionary.

        :param word: The word to be processed.
        """
        word = word.lower().replace(".", "").replace(",", "")

        if word == "":
            return

        if word in self.word_counts:
            self.word_counts[word] += 1
        else:
            self.word_counts[word] = 1

    def get_top_n(self) -> List[Tuple[str, int]]:
        """
        Returns the top N most frequent words along with their counts in descending order.

        :return: A list of tuples, where each tuple contains a word and its frequency,
                 sorted by frequency in descending order. The list contains at most `n` items.
        """
        word_list = sorted(self.word_counts.items(), key=lambda x: x[1], reverse=True)
        return word_list[:self.n]

    def display(self, text: str) -> None:
        """
        Displays the top N most frequent words and their counts from the provided text.

        :param text: The input text to process.
        :return: None. Prints the top N words and their frequencies to the console.
        """
        # Process each word in the text
        for word in text.split():
            self.process_word(word)

        print("Top words:")
        for word, count in self.get_top_n():
            print(f"{word} : {count}")
