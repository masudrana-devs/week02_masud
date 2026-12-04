user_name = input("Enter your name: ")
unit = float(input("Enter your Units: "))

if unit < 0:
    print("Unit Minus hote pare na.")
    if unit == 0:
        biddut_bill = 0
        print(f"User Name is: {user_name}")
        print(f"Your Unit is: {unit}")
        print(f"Your Demand Charge: {50}")
        print(f"Your Vat: {(biddut_bill + 50) * 0.05}")
        print(f"===============================")
        print(f"Total bill = {50 + (50*0.05):.2f}")
elif unit <= 75:
    biddut_bill = unit * 5
    print(f"User Name is: {user_name}")
    print(f"Your Unit is: {unit}")
    print(f"Your Demand Charge: {50}")
    print(f"Your Vat: {(biddut_bill + 50) * 0.05}")
    print(f"===============================")
    print(f"Total bill = {(biddut_bill+50)*0.05 + biddut_bill+50:.2f}")
    
elif unit >= 76 and unit <= 200:
    biddut_bill = (75 * 5) + (unit - 75) * 7
    print(f"User Name is: {user_name}")
    print(f"Your Unit is: {unit}")
    print(f"Your Demand Charge: {50}")
    print(f"Your Vat: {(biddut_bill + 50) * 0.05}")
    print(f"===============================")
    
    print(f"Total bill = + {(biddut_bill+50)*0.05 + biddut_bill+50:.2f}")
    
elif unit >= 201 and unit <= 300:
    biddut_bill = (75*5) + (125*7) + (unit - 200)*8
    print(f"User Name is: {user_name}")
    print(f"Your Unit is: {unit}")
    print(f"Your Demand Charge: {50}")
    print(f"Your Vat: {(biddut_bill + 50) * 0.05}")
    print(f"===============================")
    
    print(f"Total bill = {(biddut_bill+50)*0.05 + biddut_bill+50:.2f}")
   
else:
    biddut_bill = (75*5)+(125*7)+(100*8)+(unit - 300)*10
    print(f"User Name is: {user_name}")
    print(f"Your Unit is: {unit}")
    print(f"Your Demand Charge: {50}")
    print(f"Your Vat: {(biddut_bill + 50) * 0.05}")
    print(f"===============================")
    print(f"Total bill = {(biddut_bill+50)*0.05 + biddut_bill+50:.2f}")