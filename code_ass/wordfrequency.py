def count_words(words: list[str]) -> dict[str, int]:
    frequencies = {}

    for word in words:
        word = word.lower()

        cleaned_word = ""

        for ch in word:
            if ch != "," and ch != "." and ch != "!" and ch != "?":
                cleaned_word += ch

        if cleaned_word != "":
            if cleaned_word in frequencies:
                frequencies[cleaned_word] += 1
            else:
                frequencies[cleaned_word] = 1

    return frequencies


def most_frequent(freq: dict[str, int]) -> str:
    most_common_word = ""
    highest_count = 0

    for word in freq:
        if freq[word] > highest_count:
            highest_count = freq[word]
            most_common_word = word

    return most_common_word

"""
Expected Output
Input: "Python is fun, and Python is powerful!"
Output: Most frequent word: python (2)
"""

text = input("Enter a paragraph: ")

words = text.split()

frequencies = count_words(words)
word = most_frequent(frequencies)

print(f"Most frequent word: {word} ({frequencies[word]})")