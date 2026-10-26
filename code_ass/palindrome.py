def is_letter(ch: str) -> bool:
    return ("a" <= ch <= "z") or ("A" <= ch <= "Z")

def is_palindrome(text: str) -> bool:
    left = 0
    right = len(text) - 1

    while left < right:
        while left < right and not is_letter(text[left]):
            left += 1
        while left < right and not is_letter(text[right]):
            right -= 1
        if text[left].lower() != text[right].lower():
            return False
        left += 1
        right -= 1

    return True

text = input("Enter a sentence: ")
if is_palindrome(text):
    print("Palindrome")
else:
    print("Not a palindrome")

    