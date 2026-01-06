print("1. Demon Slayer part 1 Manga= 300 tk")
print("2. Bluelock part 1 Manga= 350 tk")

bill_amount=float(input("Enter total bill amount: "))
paid_amount=float(input("Enter amount paid:"))

due_amount= paid_amount-bill_amount

if due_amount>0:
    print("Your due amount is:", due_amount)
elif due_amount==0:
    print("No due amount. Bill is fully paid. ")
else:
    paid_amount<bill_amount
    print("This amount is less than the bill")






