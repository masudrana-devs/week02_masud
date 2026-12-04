
# inputs
user_name = input("Enter Your Name: ")
unit = float(input("Enter Your Units: "))

# Variable
biddut_bill = 0
demand_charge = 50



#conditonal statement

if unit < 0:
    print("Unit zero hote pare na.")
    exit()
elif unit == 0:
	biddut_bill = biddut_bill + unit * 5
elif unit <= 75:
	biddut_bill = biddut_bill + unit * 5
elif unit <= 200:
	biddut_bill = biddut_bill + (75*5) + (unit - 75) *7
elif unit <= 300:
	biddut_bill = biddut_bill + (75*5)+(125*7)+(unit-200)*8
else:
	biddut_bill = biddut_bill + (75*5)+(125*7)+(100*8)+(unit-300)*10

vat = (biddut_bill + demand_charge) * 0.05
total_bill = biddut_bill + demand_charge + vat

print(f"User Name is:               {user_name}")
print(f"Your Unit is:               {unit:.2f}")
print(f"Your Biddut Bill:           {biddut_bill:.2f}")
print(f"Your Demand Charge:         {demand_charge:.2f}")
print(f"Your Vat:                   {vat:.2f}")
print(f"============================================")
print(f"Yout Total bill is:         {total_bill:.2f}")