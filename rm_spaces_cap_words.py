sentence = input("Enter a sentence: ")

capitalized = ""
no_spaces = ""
start_of_word = True

for char in sentence:
    if char == " ":
        capitalized += char
        start_of_word = True
    else:
        if start_of_word and 'a' <= char <= 'z':
            char = chr(ord(char) - 32)

        capitalized += char

        if char != " ":
            no_spaces += char

        start_of_word = False

print(f"Capitalized: {capitalized}")
print(f"No Spaces: {no_spaces}")