prices=[]
for i in range(6):
    value=int(input("Enter the price:"))
    prices.append(value)
minimum=prices[0]
for i in range(6):
    if(prices[i]<minimum):
        minimum=prices[i]
        j=i
maximum=minimum
for i in range(j,6):
    if(prices[i]>maximum):
        maximum=prices[i]
profit=maximum-minimum
print("Profit = ",profit)
