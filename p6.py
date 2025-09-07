#Create a program to find whether given number is palindrome or not.

num=int(input("Enter the number: "))

temp=num
rev=0

while(num>0):
    temp1=num%10
    rev=rev*10+temp1
    num=num//10

if(temp==rev):
    print("The number is palindrome")
else:
    print("The number is not palindrome")
