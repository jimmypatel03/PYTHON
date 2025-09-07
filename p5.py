#Pattern A B C ....

rows=int(input("Enter number of rows for pattern: "))

for i in range(rows):
    for j in range(i + 1):
        print(chr(65 + j), end=" ")
    print()
