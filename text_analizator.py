print("---Welcome to the text analizator---\n")

text = input("Enter a text to provide analization: ")


#Creating character list
letters_alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
let_split = list(letters_alphabet)

vowel_alphabet = "aeiouAEIOU"
vowels = list(vowel_alphabet)


#Counting letters and vowels
def count(character):
    i = 0
    for letter in character:
        letter = lambda a: text.count(a)
        func = letter(character[i])
        print(f"There is {func} letters {character[i]}", end=", ")
        i += 1
#applying character function

count(let_split)
print("\n")
count(vowels)


#Outputing the length of characters and words
print(f"The length of the text has contain {len(text)} characters", end=" ")

words = text.split()

print(f"and has {len(words)} words")