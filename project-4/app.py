
from number_machine import *


num_list = []
for digit in range(1, 6):
    number = input(f"Enter your  {digit} digit numbers: ")
    num_list.append(int(digit))

number_machine = NumberMachine(num_list)

print(f"Reversed numbers:{number_machine.numbers} => {number_machine.reverse_numbers()}")
print(f"Sum of the number: {number_machine.sum_numbers()}")
print(f"Added one on each digit on the list: init List {number_machine.numbers} => {number_machine.add_one_list()}")
