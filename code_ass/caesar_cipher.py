def make_shifter(shift):
    def shift_character(ch):
        if 'a' <= ch <= 'z':
            return chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))

        elif 'A' <= ch <= 'Z':
            return chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))

        return ch

    return shift_character


message = input("Enter message: ")
shift = int(input("Enter shift: "))
mode = input("Enter mode (encrypt/decrypt): ").lower()

if mode == "decrypt":
    shift = -shift

shifter = make_shifter(shift)

result = ''.join(map(shifter, message))

print(result)