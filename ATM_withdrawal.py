account_balance = int(input("Enter avalable balance: "))
withdrawal_amount = int(input("Enter withdrawal amount: "))

if withdrawal_amount> account_balance:
    print("insufficent balance")
if account_balance> withdrawal_amount:
    print("payment is processing....")

if withdrawal_amount %100==0:
      print("processing...")
else:
     print("Enter the amount in multiple of hundread")

print("transaction succesful")
print("Remaning balance : ", account_balance-withdrawal_amount )





 