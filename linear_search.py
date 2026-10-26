values =  [14, 7, 22, 9, 7, 31, 7, 5]
target = int(input("Enter a number: ")) 
result = []
found = False

for i in range(len(values)):
    if values[i] == target:
        result.append(i)
        found = True
if found:
    print(f"Found at indices: {result} | Count: {len(result)} | First : {result[0]} | Last: {result[-1]}")
else:
    print("Target not found")
