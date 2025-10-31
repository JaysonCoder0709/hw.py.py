b = int(input("Please enter the total amount you have to pay: "))
a = int(input("Please enter the amount you will pay right now: "))
if a < b:
 b = a - b
 print("\nMoney you have to pay: ", a)
else:
 print("You have payed more than", b)