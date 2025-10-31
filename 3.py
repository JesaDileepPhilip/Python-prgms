num=[]
for i in range(10):
    value=int(input("Enter number:"))
    num.append(value)

checked1=[]
checked2=[]
for i in range(10):
    for j in range(i+1,10):
        if(num[i]==num[j]):
            checked1.append(num[i])
            break
    if(num[i] not in checked1):
        checked2.append(num[i])

print("Duplicates present for ", checked1)
print("Distinct are ", checked2)