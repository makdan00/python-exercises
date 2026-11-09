def compress_string(value):
    if not value:
        return ""
    
    compressed_parts = []
    current_char = value[0]
    count = 1
    
    for i in range(1, len(value)):
        if value[i] == current_char:
            count += 1
        else:
            compressed_parts.append(current_char + str(count))
            current_char = value[i]
            count = 1
            
    compressed_parts.append(current_char + str(count))
    
    return "".join(compressed_parts)

print(compress_string("aaabbc"))
print(compress_string("abcd"))    
print(compress_string("aaa"))    
print(compress_string("aabbaa")) 
print(compress_string("aA"))     

-----------------------------------------

def rle_encode(text):
    if text == "":
        return ""

    encoded = ""
    count = 1
    i = 1

    while i < len(text):

        if text[i] == text[i - 1]:
            count += 1

        else:
            encoded += text[i - 1] + str(count)
            count = 1

        i += 1

    encoded += text[-1] + str(count)

    return encoded


def rle_decode(encoded):
    decoded = ""
    i = 0

    while i < len(encoded):

        letter = encoded[i]
        i += 1

        count = ""

        while i < len(encoded) and encoded[i].isdigit():
            count += encoded[i]
            i += 1

        decoded += letter * int(count)

    return decoded


# Bonus: Compression ratio
def compression_ratio(text):

    if text == "":
        return 0

    encoded = rle_encode(text)

    return len(encoded) / len(text)


# Tests
test_cases = [
    "aaabbc",
    "aaaaaaaaaaaab",
    "abcde",
    "wwwwwwwwwwww",
    "",
    "aabbbbbcccc"
]

for text in test_cases:

    encoded = rle_encode(text)
    decoded = rle_decode(encoded)

    print("Original:", text)
    print("Encoded:", encoded)
    print("Decoded:", decoded)
    print("Round trip:", decoded == text)
    print("Compression ratio:", compression_ratio(text))
    print()


# Example where compression makes the string longer
print(rle_encode("abcde"))
