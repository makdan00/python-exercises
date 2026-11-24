def fizzbuzz_plus(n:int) -> list[str]:
    result = []
    
    if n <= 0:
        return result
    
    for num in range(1, n+1):
        strings = ""
        if num % 3 == 0:
            strings += "Fizz"
        if num % 5 == 0:
            strings += "Buzz"
        if num % 7 == 0:
            strings += "Bazz"
        if num % 3 != 0 and num % 5 != 0 and num % 7 != 0:
            strings += str(num)
        result.append(strings)

    return result
print(fizzbuzz_plus(0))

