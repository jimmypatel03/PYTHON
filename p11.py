#Write a pythoon program to generate and print a dictonary that contains a number(between 1 and n) in the form(x,x*x).

n = int(input("Enter a number to create dictionary: "))
square_dict = {x: x * x for x in range(1, n + 1)}
print("Square dictionary:", square_dict)
