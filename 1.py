num=[]
n=int(input("Enter total no:"))
for x in range(n):
    value=int(input("Enter no:"))
    num.append(value)
target=int(input("Enter target:"))
i=0
j=0
for i in range(n):
    for j in range(n):
        if(num[i]+num[j]==target):
            print("The indices are: ",i,j)
