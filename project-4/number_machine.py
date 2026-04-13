from typing import List


class NumberMachine:
    """
    A class to perform various operations on a list of numbers, such as reversing,
    summing, and adding 1 to each number (with wraparound at 10).
    """
    def __init__(self, numbers: List[int]):
        """
        Initializes the NumberMachine with a list of numbers.

        :param numbers: List of integers to operate on.
         """
        self.numbers = numbers
    def reverse_numbers(self) -> List[int]:
        """
        Reverses the order of the numbers in the list.

        :return: A new list with numbers in reverse order.
        """
        reversed_numbers = []
        for number in self.numbers[:: -1]:
            reversed_numbers.append(number)
        return reversed_numbers
    def sum_numbers(self) -> int:
        """
        Calculates the sum of all the numbers in the list.

        :return: The sum of the numbers.
        """
        sum_of_numbers = 0
        for number in self.numbers:
            sum_of_numbers += number
        return sum_of_numbers
    def add_one_list(self):
        """
       Adds 1 to each number in the list, with a wraparound at 10 (e.g., 9 becomes 0).

       :return: A new list with each number incremented by 1, modulo 10.
        """
        new_list = []
        for i in self.numbers:
            new_value = (i + 1) % 10
            new_list.append(new_value)
        return new_list
