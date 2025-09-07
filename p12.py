#Count character type

def count_chars(s):
    upper = lower = digit = other = 0
    for char in s:
        if char.isupper():
            upper +=1
        elif char.islower():
            lower +=1
        elif char.isdigit():
            digit +=1
        else:
            other +=1

    print("Upper: ", upper)
    print("Lower: ", lower)
    print("Digits: ", digit)
    print("Others: ", other)

count_chars(input("\nEnter string to analyze: "))
