from frequent_word import *

text = input("Enter your text: ")
num_words = int(input("Enter number of top words to display: "))
obj = TopNFrequentWords(num_words)
obj.display(text)
