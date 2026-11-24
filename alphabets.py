def count_letters(text:str) -> tuple[int]:
    vowels = 0
    consonants = 0

    if not text:
        return (vowels, consonants)

    for ch in text:
        if "a" <= ch.lower() <= "z":
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1
        pass

    return (vowels, consonants)

print(count_letters("Hello, World 123"))