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
