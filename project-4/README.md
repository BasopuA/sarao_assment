# NumberMachine (Python)
## Description

This project provides a NumberMachine class to perform various operations on a list of numbers. The class includes methods for:

Reversing the order of numbers
Summing the numbers
Adding 1 to each number, with wraparound at 10
How It Works

## The class:

Reverses the numbers: The reverse_numbers method reverses the order of the numbers in the list.
Sums the numbers: The sum_numbers method calculates the sum of all numbers in the list.
Adds 1 to each number with wraparound at 10: The add_one_list method adds 1 to each number, and if a number is 9, it wraps around to 0.
Methods
__init__(self, numbers: List[int]): Initializes the NumberMachine with a list of integers.
reverse_numbers(self) -> List[int]: Reverses the order of the numbers in the list and returns the reversed list.
sum_numbers(self) -> int: Returns the sum of all the numbers in the list.
add_one_list(self) -> List[int]: Adds 1 to each number in the list, with wraparound at 10, and returns the modified list.

## How to Run It

Open your terminal and navigate to the project folder:

git clone : https://github.com/abasopu/Anele.git
cd project-4
python3 app.py