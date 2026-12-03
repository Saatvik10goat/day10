print("=======ATM CASH DISPENSER========")
total_100= total_50 = total_20 =total_10 =total_5 =total_1=0
customers_served=0
total_dispensed=0
serving=True

while serving:
    name=input("Enter customer name: ")
    amount=int(input("Enter withdrawl Amount "))
    if amount<=0:
        print("Invalid Amount! Pls enter a positive number.")
        continue
    print(f"\n Dispensing {amount} units for {name}")

    remaining=amount
    index=1
    while index<=6:
        if index==1: value=100
        elif index==2: value=50
        elif index==3: value=20
        elif index==4: value=10
        elif index==5: value=5
        else:
            value=1

        count=remaining//value
        if count>0:
            print(f"{count}*{value}-unit nodes={count*value}")
            remaining -=count*value
            if value==100: total_100+=count
            elif value==50: total_50+=count
            elif value==20: total_20+=count
            elif value==10: total_10+=count
            elif value==5: total_5+=  count
            else:total_1+=count
        index+=1
    customers_served+=1
    total_dispensed+=amount
    print("Transation Completed!",name)
    again=input("Next customer (yes/no)")

    if again !="yes":
        serving=False

print("Daily denomination report.")
for slot in range(1,7):
    if slot==1: value,total=100,total_100
    elif slot==2: value,total=50,total_50
    elif slot==3: value,total=20,total_20
    elif slot==4: value,total=10,total_10
    elif slot==5: value,total=5,total_5
    else:value,total=1,total_1

    if total>0:
        print(f"{value} unit notes dispensed {total}")
        for note in range(total):
            print("=",end="")
        print()
print("customers served ",customers_served)
print("total dispensed unit ",total_dispensed)
print("ATM Session CLOSED for today,")
