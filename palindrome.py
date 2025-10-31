number=int(input("Enter a number:"))
num=number
rev=0
while(number!=0):
    num1=number%10
    rev=rev*10+num1
    number=number//10
if(num==rev):
    print("Palindrome")
else:
    print("Not Palindrome")
