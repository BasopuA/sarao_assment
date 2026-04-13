import string
class Pangram:
    """
       A class to check whether a given text is a pangram or not.
       A pangram is a sentence that contains every letter of the alphabet at least once.
    """
    def __init__(self, text):
        """
           Initializes the Pangram instance with the text to be checked.

           :param text: The input text to check.
        """
        self.text = text
    def is_pangram(self)->bool:
        """
            Checks if the provided text is a pangram.

            A pangram is a sentence that contains every letter of the English alphabet
            at least once. The check is case-insensitive.

            :return: True if the text is a pangram, False otherwise.
        """
        text = self.text.lower()
        for ascii_letter in string.ascii_lowercase:
            if ascii_letter not  in text:
                return False
        return True
