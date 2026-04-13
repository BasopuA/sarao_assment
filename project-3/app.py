from pangram import Pangram

text = input("Enter your text: ")
pangram = Pangram(text)

print(f"Is the text a pangram: {pangram.is_pangram()}")