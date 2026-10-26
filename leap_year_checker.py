year = input("Enter a year: ")
try:
    year= int(year)
    if year % 4 == 0 and year % 100 != 0:
        print(f"{year} is a leap year")
        
    elif year % 100 == 0 and year % 400 == 0:
        print(f"{year} is a leap year")
    else:
        print(f"{year} is not a leap year")
except (ValueError, TypeError):
    print("Enter a valid number")
