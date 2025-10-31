nums=[]
n=int(input("Enter total no:"))
for x in range(n):
    value=int(input("Enter no:"))
    nums.append(value)
y=[]
i=1
j=1
k=1
for i in range(n):
    for j in range(n):
        for k in range(n):
            if(i!=j and j!=k and i!=k):
                if(nums[i]+nums[j]+nums[k]==0):
                    x=[nums[i],nums[j],nums[k]]
                    x.sort()
                    if x not in y:
                        y.append(x)
                        print(x)