#Using while loop print Fibonacci series.

count=int(input("Enter number of fibonacci term: "))
a,b=0,1
i=0
print("Fibonacci Series:")
while i < count:
    print(a, end="")
    a, b = b,a + b
    i +=1
print()
